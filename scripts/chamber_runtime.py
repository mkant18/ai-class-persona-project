"""Durable, local protocol broker. This is not a secure worker sandbox."""

import hashlib
import copy
import json
import os
import re
import secrets
import socketserver
import threading
from pathlib import Path

from scripts.chamber_forum import Forum, MAIN_CHAMBER, LEGACY_BALLOT_POLICY
from scripts.runtime_ownership import acquire_lifecycle


OPERATIONS = {"post", "read", "advance", "candidate", "supplement", "approve_abstention",
              "vote", "tally", "brief"}


def _sync_append(path, record):
    data = (json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode()
    with path.open("ab") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def _atomic_json(path, value):
    pending = path.with_suffix(".tmp")
    with pending.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, sort_keys=True)
        stream.flush()
        os.fsync(stream.fileno())
    pending.replace(path)


class BrokerRuntime:
    """One trusted coordinator process owns this object and its store."""

    def __init__(self, directory, roster=None, clerks=None, question=None, *, mode="secure", rounds=3,
                 ballot_policy=None):
        if mode != "protocol":
            raise RuntimeError("Secure worker and model gateway capability denial unverified; secure invocation blocked")
        self.path = Path(directory)
        self.lock = threading.RLock()
        self._poisoned = False
        lock_path = self.path / "runtime.lock"
        self._owner_file = None
        self._lifecycle_file = None
        try:
            try:
                self._lifecycle_file = acquire_lifecycle(lock_path)
            except OSError as exc:
                raise RuntimeError("Case store already owned or undergoing retention") from exc
            self.path.mkdir(parents=True, exist_ok=True)
            self._owner_file = lock_path.open("r+b" if lock_path.exists() else "w+b")
            if self._owner_file.seek(0, os.SEEK_END) == 0:
                self._owner_file.write(b"\0")
                self._owner_file.flush()
            self._owner_file.seek(0)
            try:
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(self._owner_file.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(self._owner_file.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError as exc:
                raise RuntimeError("Case store already owned by another broker") from exc
            self._admin = secrets.token_urlsafe(32)
            config_path = self.path / "config.json"
            if config_path.exists():
                config = json.loads(config_path.read_text(encoding="utf-8"))
                if config.get("main_chamber") != MAIN_CHAMBER:
                    raise RuntimeError("Case channel version mismatch; preserve store and use its matching runtime; no automatic migration")
                if any(value is not None for value in (roster, clerks, question)):
                    raise ValueError("Existing case must be reopened without new inputs")
                if ballot_policy is not None and ballot_policy != config.get("ballot_policy", LEGACY_BALLOT_POLICY):
                    raise ValueError("Existing ballot policy cannot be changed")
            else:
                if roster is None or clerks is None or question is None:
                    raise ValueError("New case requires roster, clerks and question")
                # Validate before leaving any durable case file.
                policy = LEGACY_BALLOT_POLICY if ballot_policy is None else ballot_policy
                Forum(roster, clerks, question, mode="protocol", rounds=rounds, ballot_policy=policy)
                config = dict(roster=roster, clerks=clerks, question=question, rounds=rounds,
                              mode="instruction-only protocol", main_chamber=MAIN_CHAMBER)
                if policy != LEGACY_BALLOT_POLICY:
                    config["ballot_policy"] = policy
                _atomic_json(config_path, config)
            self.forum = Forum(config["roster"], config["clerks"], config["question"],
                               mode="protocol", rounds=config["rounds"],
                               ballot_policy=config.get("ballot_policy", LEGACY_BALLOT_POLICY))
            self.sessions_path = self.path / "sessions.jsonl"
            self.journal_path = self.path / "operations.jsonl"
            self._sessions = {}
            self._issued_tokens = set()
            self._load_sessions()
            self._recover()
        except BaseException:
            # A retained constructor traceback must not retain store ownership.
            try:
                self.close()
            except OSError:
                pass  # Preserve the original configuration/replay failure.
            raise

    @staticmethod
    def _digest(token):
        return hashlib.sha256(token.encode()).hexdigest()

    def close(self):
        with self.lock:
            try:
                if self._owner_file is not None:
                    self._owner_file.close()
            finally:
                if self._lifecycle_file is not None:
                    self._lifecycle_file.close()

    def __del__(self):
        owner = getattr(self, "_owner_file", None)
        try:
            if owner is not None:
                owner.close()
        finally:
            lifecycle = getattr(self, "_lifecycle_file", None)
            if lifecycle is not None:
                lifecycle.close()

    @staticmethod
    def _lines(path):
        if not path.exists():
            return []
        raw = path.read_bytes()
        if raw and not raw.endswith(b"\n"):
            raise RuntimeError("Incomplete durable record; manual recovery required")
        return [json.loads(line) for line in raw.splitlines()]

    def _load_sessions(self):
        for row in self._lines(self.sessions_path):
            if row.get("actor") not in self.forum.credentials or len(row.get("digest", "")) != 64:
                raise RuntimeError("Invalid session journal")
            self._sessions[row["digest"]] = (row["actor"], row["phase"], row["round"])

    def issue_session(self, admin_key, actor):
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            self._deny("invalid coordinator authority")
            raise PermissionError("Coordinator authority required")
        if actor not in self.forum.credentials:
            self._deny("unknown worker")
            raise ValueError("Unknown worker")
        token = secrets.token_urlsafe(32)
        digest = self._digest(token)
        with self.lock:
            self._require_healthy()
            row = dict(actor=actor, digest=digest, phase=self.forum.phase, round=self.forum.round)
            try:
                _sync_append(self.sessions_path, row)
            except OSError:
                self._poisoned = True
                raise
            self._sessions[digest] = (actor, row["phase"], row["round"])
            self._issued_tokens.add(token)
        return token

    @property
    def coordinator_key(self):
        """Trusted coordinator only; never hand this to a worker or model."""
        return self._admin

    def _recover(self):
        pending = {}
        self._requests = {}
        last = 0
        for row in self._lines(self.journal_path):
            seq = row.get("seq")
            if row.get("state") == "denied" and seq == 0:
                continue
            if type(seq) is not int or seq < 1:
                raise RuntimeError("Invalid operation journal")
            if row.get("state") == "intent":
                if seq != last + 1 or seq in pending:
                    raise RuntimeError("Operation journal sequence invalid")
                pending[seq] = row
                last = seq
                try:
                    result = self._apply(row["actor"], row["operation"], row["params"])
                    pending[seq] = (row, "accepted", result)
                except (ValueError, PermissionError, TypeError) as exc:
                    pending[seq] = (row, "rejected", dict(error=type(exc).__name__, reason=str(exc)))
            elif row.get("state") == "result" and seq in pending:
                intent = pending.pop(seq)
                if row.get("status") != intent[1] or row.get("value") != intent[2]:
                    raise RuntimeError("Journal outcome mismatch")
                key = (intent[0]["actor"], intent[0]["request_id"])
                self._requests[key] = (intent[0]["fingerprint"], row)
            else:
                raise RuntimeError("Operation journal outcome invalid")
        self._next_seq = last + 1
        for seq, outcome in pending.items():
            row = dict(seq=seq, state="result", status=outcome[1], value=outcome[2], recovered=True)
            _sync_append(self.journal_path, row)
            self._requests[(outcome[0]["actor"], outcome[0]["request_id"])] = (outcome[0]["fingerprint"], row)

    def _apply(self, actor, operation, params):
        if operation not in OPERATIONS or not isinstance(params, dict):
            raise ValueError("Unsupported broker operation")
        credential = (self.forum.coordinator if actor == "coordinator"
                      else self.forum.credentials[actor])
        return getattr(self.forum, operation)(credential, **params)

    def _require_healthy(self):
        if self._owner_file.closed:
            raise RuntimeError("Case store is closed")
        if self._poisoned:
            raise RuntimeError("Durable write failed; broker must be reopened before further work")

    def _deny(self, reason):
        with self.lock:
            self._require_healthy()
            try:
                _sync_append(self.journal_path, dict(seq=0, state="denied", reason=reason))
            except OSError:
                self._poisoned = True
                raise

    def _invoke(self, actor, request_id, operation, params, session_token=None):
        if not isinstance(request_id, str) or not 1 <= len(request_id) <= 128:
            self._deny("invalid request ID")
            raise ValueError("Request ID required")
        if not isinstance(operation, str) or not isinstance(params, dict):
            self._deny("invalid broker request")
            raise ValueError("Invalid broker request")
        # No issued bearer token may be smuggled into an archived artifact.
        encoded = json.dumps([request_id, operation, params], ensure_ascii=False, sort_keys=True)
        secrets_to_block = (self._admin, *self.forum.credentials.values(), *self._issued_tokens,
                            *((session_token,) if session_token else ()))
        token_strings = re.findall(r"[A-Za-z0-9_-]{43,}", encoded)
        if (any(secret in encoded for secret in secrets_to_block)
                or any(self._digest(candidate[offset:offset + 43]) in self._sessions
                       for candidate in token_strings for offset in range(len(candidate) - 42))):
            self._deny("credential in artifact")
            raise ValueError("Credential in artifact denied")
        fingerprint = hashlib.sha256(json.dumps([operation, params], sort_keys=True,
                                                ensure_ascii=False).encode()).hexdigest()
        with self.lock:
            self._require_healthy()
            key = (actor, request_id)
            prior = self._requests.get(key)
            if prior:
                if prior[0] != fingerprint:
                    self._deny("request ID payload mismatch")
                    raise ValueError("Request ID reused with different payload")
                outcome = prior[1]
                if outcome["status"] == "rejected":
                    error_type = {"PermissionError": PermissionError, "TypeError": TypeError}.get(
                        outcome["value"]["error"], ValueError)
                    raise error_type(outcome["value"]["reason"])
                return json.loads(json.dumps(outcome["value"]))
            seq = self._next_seq
            self._next_seq += 1
            try:
                _sync_append(self.journal_path, dict(seq=seq, state="intent", actor=actor,
                                                      request_id=request_id, fingerprint=fingerprint,
                                                      operation=operation, params=params))
            except OSError:
                self._poisoned = True
                raise
            try:
                result = self._apply(actor, operation, params)
            except (ValueError, PermissionError, TypeError) as exc:
                outcome = dict(seq=seq, state="result", status="rejected",
                               value=dict(error=type(exc).__name__, reason=str(exc)))
                try:
                    _sync_append(self.journal_path, outcome)
                except OSError:
                    self._poisoned = True
                    raise
                self._requests[key] = (fingerprint, outcome)
                raise
            outcome = dict(seq=seq, state="result", status="accepted", value=result)
            try:
                _sync_append(self.journal_path, outcome)
            except OSError:
                self._poisoned = True
                raise
            self._requests[key] = (fingerprint, outcome)
            return json.loads(json.dumps(result))

    def call(self, session_token, request_id, operation, **params):
        if not isinstance(session_token, str):
            self._deny("invalid session")
            raise PermissionError("Invalid session")
        with self.lock:
            session = self._sessions.get(self._digest(session_token))
            if session is None or session[1:] != (self.forum.phase, self.forum.round):
                self._deny("invalid session")
                raise PermissionError("Invalid session")
            return self._invoke(session[0], request_id, operation, params, session_token)

    def coordinator_call(self, admin_key, request_id, operation, **params):
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            self._deny("invalid coordinator authority")
            raise PermissionError("Coordinator authority required")
        return self._invoke("coordinator", request_id, operation, params)

    def lookup_request(self, admin_key, actor, request_id, operation, params):
        """Coordinator-only exact outcome lookup, including after phase advance.

        No operation is applied and no worker session is restored. Used to repair
        supervisor acceptance artifacts after broker success without generating
        or posting again. The exact payload must match the durable request.
        """
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            raise PermissionError("Coordinator authority required")
        if (not isinstance(actor, str) or actor not in self.forum.credentials
                or not isinstance(request_id, str) or not 1 <= len(request_id) <= 128
                or not isinstance(operation, str) or operation not in OPERATIONS
                or not isinstance(params, dict)):
            raise ValueError("Invalid exact request lookup")
        fingerprint = hashlib.sha256(json.dumps([operation, params], sort_keys=True,
                                                ensure_ascii=False).encode()).hexdigest()
        with self.lock:
            self._require_healthy()
            prior = self._requests.get((actor, request_id))
            if prior is None:
                return None
            if prior[0] != fingerprint:
                raise ValueError("Request ID reused with different payload")
            return json.loads(json.dumps(prior[1]))

    def preflight_post(self, admin_key, actor, channel, kind):
        """Check the existing Forum policy on an inert copy before generation.

        No session, journal intent, body or event is created in the actual case.
        The real submission is still checked again when applied.
        """
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            raise PermissionError("Coordinator authority required")
        with self.lock:
            self._require_healthy()
            if not isinstance(actor, str) or actor not in self.forum.credentials:
                raise ValueError("Unknown worker")
            preview = copy.deepcopy(self.forum)
            preview.post(preview.credentials[actor], channel, kind, "SYNTHETIC_PREFLIGHT_ONLY")

    def snapshot_view(self, admin_key, actor):
        """Coordinator-only snapshot of exactly what this actor may read now."""
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            raise PermissionError("Coordinator authority required")
        with self.lock:
            self._require_healthy()
            if actor not in self.forum.credentials:
                raise ValueError("Unknown worker")
            events = copy.deepcopy(self.forum.read(self.forum.credentials[actor]))
            return dict(actor=actor, phase=self.forum.phase, round=self.forum.round,
                        events=events, sha256=hashlib.sha256(json.dumps(
                            events, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                            allow_nan=False).encode("utf-8")).hexdigest())

    def preflight_operation(self, admin_key, actor, operation, params):
        """Apply a synthetic operation to an inert Forum copy before inference."""
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            raise PermissionError("Coordinator authority required")
        if operation not in {"post", "candidate", "vote", "brief"} or not isinstance(params, dict):
            raise ValueError("Invalid worker operation preflight")
        with self.lock:
            self._require_healthy()
            if actor not in self.forum.credentials:
                raise ValueError("Unknown worker")
            preview = copy.deepcopy(self.forum)
            credential = preview.credentials[actor]
            values = dict(params)
            if operation == "vote":
                eligible = preview.eligible_answers(actor)
                if not eligible:
                    raise ValueError("No eligible frozen candidates available for vote preflight")
                values.update(answer=eligible[0], nomination=actor,
                              rationale="SYNTHETIC_PREFLIGHT_ONLY")
            else:
                values["body"] = "SYNTHETIC_PREFLIGHT_ONLY"
            getattr(preview, operation)(credential, **values)

    def export(self, admin_key, directory):
        if not isinstance(admin_key, str) or not secrets.compare_digest(admin_key, self._admin):
            self._deny("invalid coordinator authority")
            raise PermissionError("Coordinator authority required")
        with self.lock:
            self._require_healthy()
            return self.forum.export(self.forum.coordinator, directory)


class _Handler(socketserver.StreamRequestHandler):
    def handle(self):
        self.request.settimeout(10)
        try:
            line = self.rfile.readline(1_000_001)
            if len(line) > 1_000_000 or not line.endswith(b"\n"):
                raise ValueError("Invalid request size")
            request = json.loads(line)
            if not isinstance(request, dict) or not isinstance(request.get("params"), dict):
                raise ValueError("Invalid request")
            result = self.server.runtime.call(request.get("session"), request.get("request_id"),
                                              request.get("operation"),
                                              **request["params"])
            response = dict(ok=True, result=result)
        except (ValueError, PermissionError, TypeError, TimeoutError) as exc:
            # Malformed frames may contain credentials; retain type, never raw input.
            self.server.runtime._deny("transport rejection: " + type(exc).__name__)
            response = dict(ok=False, error=type(exc).__name__, message=str(exc))
        self.wfile.write((json.dumps(response, ensure_ascii=False) + "\n").encode())


class BrokerServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = False
    daemon_threads = True

    def __init__(self, runtime):
        super().__init__(("127.0.0.1", 0), _Handler)
        self.runtime = runtime
