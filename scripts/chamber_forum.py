"""Coordinator-only channel broker. No network service or worker sandbox."""

import hashlib
import json
import re
import secrets
from collections import Counter
from pathlib import Path


MAIN_CHAMBER = "MAIN_Chamber"
LEGACY_BALLOT_POLICY = "single-v1"
NO_SELF_RUNOFF = "no-self-runoff-v1"


class Forum:
    def __init__(self, roster, clerks, question, *, mode="secure", rounds=3,
                 ballot_policy=LEGACY_BALLOT_POLICY):
        if mode != "protocol":
            raise RuntimeError("Secure runner isolation unavailable; secure cases are blocked")
        actors = list(roster) + list(clerks)
        if (not roster or len(set(actors)) != len(actors)
                or any(not isinstance(a, str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", a)
                       or a == "coordinator" for a in actors)
                or any(owner not in roster for owner in clerks.values())
                or any(j not in clerks.values() for j in roster)
                or type(rounds) is not int or not 1 <= rounds <= 20):
            raise ValueError("Unique valid identities, clerks for every justice and 1..20 rounds required")
        self._text(question)
        if ballot_policy not in {LEGACY_BALLOT_POLICY, NO_SELF_RUNOFF}:
            raise ValueError("Unknown ballot policy")
        if ballot_policy == NO_SELF_RUNOFF and (len(roster) < 3 or len(roster) % 2 != 1):
            raise ValueError("No-self runoff requires an odd roster of at least three")
        self.roster, self.clerks = tuple(roster), dict(clerks)
        self.ballot_policy, self.ballot_round = ballot_policy, 1
        self.candidate_owners, self.runoff_candidates = {}, []
        self.rounds, self.round, self.phase = rounds, 1, "initial"
        self.coordinator = secrets.token_urlsafe(32)
        self.credentials = {a: secrets.token_urlsafe(32) for a in actors}
        self._identities = {v: k for k, v in self.credentials.items()}
        self._identities[self.coordinator] = "coordinator"
        self.events, self.answers, self.ballots, self.approvals, self.briefs = [], {}, {}, {}, {}
        self.result = None
        self._event("coordinator", MAIN_CHAMBER, "question", question)

    @staticmethod
    def _text(value):
        if not isinstance(value, str) or not value.strip() or len(value) > 200000:
            raise ValueError("Nonempty text of at most 200000 characters required")

    def _actor(self, credential):
        if not isinstance(credential, str) or credential not in self._identities:
            raise PermissionError("Invalid capability")
        return self._identities[credential]

    def _admin(self, credential):
        if self._actor(credential) != "coordinator":
            raise PermissionError("Coordinator operation")

    def _event(self, actor, channel, kind, body):
        event = dict(id=len(self.events) + 1, actor=actor, channel=channel,
                     phase=self.phase, round=self.round, kind=kind, body=body)
        self.events.append(event)
        return event["id"]

    def _owner(self, actor):
        return self.clerks.get(actor, actor)

    def post(self, credential, channel, kind, body):
        actor = self._actor(credential)
        self._text(body)
        if actor == "coordinator":
            if channel != MAIN_CHAMBER or kind != "notice":
                raise PermissionError("Coordinator may post MAIN_Chamber procedural notices only")
        else:
            owner = self._owner(actor)
            if kind == "research-request":
                allowed = self.phase in {"initial", "memorandum"} and channel == owner
            else:
                expected = {"initial": "clerk-note" if actor in self.clerks else "initial",
                            "memorandum": "memorandum", "argument": "argument"}.get(self.phase)
                allowed = kind == expected and channel == (MAIN_CHAMBER if self.phase == "argument" else owner)
                if self.phase != "initial" and actor in self.clerks:
                    allowed = False
                if any(e["actor"] == actor and e["kind"] == kind and e["phase"] == self.phase
                       and e["round"] == self.round for e in self.events):
                    allowed = False
            if not allowed:
                raise PermissionError("Channel, role, phase or duplicate submission denied")
        return self._event(actor, channel, kind, body)

    def read(self, credential):
        actor = self._actor(credential)
        visible = []
        for e in self.events:
            allow = actor == "coordinator" or e["actor"] == actor
            if e["channel"] == MAIN_CHAMBER:
                allow |= not (e["kind"] in {"argument", "candidate"} and self.phase == "argument"
                              and e["round"] == self.round)
            elif actor in self.roster:
                allow |= e["channel"] == actor and self.phase != "initial"
                allow |= self.phase in {"argument", "ballot", "briefs", "closed", "deadlocked"} and e["kind"] in {"initial", "clerk-note", "memorandum"}
            if allow:
                visible.append(e)
        # Never hand mutable coordinator records to a caller.
        return json.loads(json.dumps(visible))

    def advance(self, credential):
        self._admin(credential)
        if self.phase == "runoff":
            self.ballots, self.approvals = {}, {}
            self.ballot_round, self.round = 2, self.round + 1
            self.phase = "ballot"
            self._event("coordinator", MAIN_CHAMBER, "runoff", {
                "candidate_ids": list(self.runoff_candidates), "ballot_round": 2,
                "rule": "Top two by first-ballot count; cutoff ties use frozen proposer roster order. "
                        "Self-votes remain forbidden; strict majority of the full roster required."})
            return
        if self.phase == "initial":
            needed = set(self.roster) | set(self.clerks)
            received = {e["actor"] for e in self.events if e["kind"] in {"initial", "clerk-note"}}
            next_phase = "memorandum"
        elif self.phase in {"memorandum", "argument"}:
            needed = set(self.roster)
            received = {e["actor"] for e in self.events if e["kind"] == self.phase and e["round"] == self.round}
            next_phase = "argument" if self.phase == "memorandum" or self.round < self.rounds else "ballot"
            if next_phase == "ballot" and not self.answers:
                raise ValueError("Register frozen answer candidates before voting")
            if (next_phase == "ballot" and self.ballot_policy == NO_SELF_RUNOFF
                    and len(self.answers) < 2):
                raise ValueError("No-self voting requires at least two candidates")
        else:
            raise ValueError("Use tally or complete briefs for this phase")
        if needed != received:
            raise ValueError("Missing independent submissions: " + ", ".join(sorted(needed - received)))
        if self.phase == "argument" and next_phase == "argument":
            self.round += 1
        self.phase = next_phase
        self._event("coordinator", MAIN_CHAMBER, "phase", self.phase)

    def candidate(self, credential, answer_id, body):
        actor = self._actor(credential)
        self._text(body)
        if (actor not in self.roster or self.phase != "argument"
                or not isinstance(answer_id, str) or not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", answer_id)
                or answer_id in self.answers):
            raise PermissionError("Only justices register unique answers during argument")
        if self.ballot_policy == NO_SELF_RUNOFF and actor in self.candidate_owners.values():
            raise PermissionError("One candidate per justice under no-self runoff policy")
        self.answers[answer_id] = body
        self.candidate_owners[answer_id] = actor
        self._event(actor, MAIN_CHAMBER, "candidate", dict(id=answer_id, answer=body))

    def supplement(self, credential, supplement_id, body):
        self._admin(credential)
        self._text(body)
        if (self.phase != "argument" or not isinstance(supplement_id, str)
                or not re.fullmatch(r"[a-z][a-z0-9-]{0,63}", supplement_id)
                or any(e["kind"] == "evidence-supplement" and e["body"]["id"] == supplement_id
                       for e in self.events)
                or any(e["phase"] == "argument" and e["round"] == self.round
                       and e["kind"] in {"argument", "candidate"} for e in self.events)):
            raise PermissionError("Unique shared evidence only before an argument round starts")
        return self._event("coordinator", MAIN_CHAMBER, "evidence-supplement",
                           dict(id=supplement_id, text=body))

    def approve_abstention(self, credential, actor, decision):
        self._admin(credential)
        self._text(decision)
        if actor not in self.roster or self.phase != "ballot" or actor in self.ballots:
            raise ValueError("Approve before ballot; reference Michael's public decision")
        self.approvals[actor] = decision
        self._event("coordinator", MAIN_CHAMBER, "abstention-approval", dict(actor=actor, decision=decision))

    def eligible_answers(self, actor):
        candidates = self.runoff_candidates or list(self.answers)
        return [answer for answer in candidates if self.ballot_policy != NO_SELF_RUNOFF
                or self.candidate_owners[answer] != actor]

    def vote(self, credential, answer, rationale, nomination=None):
        actor = self._actor(credential)
        self._text(rationale)
        if actor not in self.roster or self.phase != "ballot" or actor in self.ballots:
            raise PermissionError("One sealed ballot per justice in ballot phase")
        if answer is None:
            if actor not in self.approvals or nomination is not None:
                raise ValueError("Abstention requires recorded approval and no nomination")
        elif answer not in self.answers or nomination not in self.roster:
            raise ValueError("Frozen answer and roster author nomination required")
        elif answer not in self.eligible_answers(actor):
            raise ValueError("Self-vote or non-finalist vote forbidden by frozen ballot policy")
        self.ballots[actor] = dict(answer=answer, rationale=rationale, nomination=nomination)
        # Ballots stay in own chamber until tally; public publication is a separate event.
        self._event(actor, actor, "ballot", self.ballots[actor])

    def tally(self, credential):
        self._admin(credential)
        if self.phase != "ballot" or set(self.ballots) != set(self.roster):
            raise ValueError("All ballots required before tally")
        counts = Counter(b["answer"] for b in self.ballots.values() if b["answer"] is not None)
        winner = next((a for a, n in counts.items() if n > len(self.roster) / 2), None)
        supporters = [j for j in self.roster if winner is not None and self.ballots[j]["answer"] == winner]
        nominations = Counter(self.ballots[j]["nomination"] for j in supporters
                              if self.ballots[j]["nomination"] in supporters)
        author = max(supporters, key=lambda j: nominations[j], default=None)
        self.result = dict(answer=winner, author=author, counts=dict(counts), denominator=len(self.roster),
                           nominations=dict(nominations), ballots=self.ballots)
        self.phase = "briefs" if winner else "deadlocked"
        if self.ballot_policy == NO_SELF_RUNOFF:
            if winner is None and self.ballot_round == 1 and len(counts) >= 2:
                self.runoff_candidates = sorted(counts, key=lambda answer: (
                    -counts[answer], self.roster.index(self.candidate_owners[answer])))[:2]
                self.phase = "runoff"
            self.result.update(ballot_policy=self.ballot_policy, ballot_round=self.ballot_round,
                               runoff_candidates=list(self.runoff_candidates),
                               shortlist_rule="count descending, then frozen proposer roster order")
        self._event("coordinator", MAIN_CHAMBER, "tally", self.result)
        return json.loads(json.dumps(self.result))

    def brief(self, credential, kind, body):
        actor = self._actor(credential)
        self._text(body)
        if self.phase != "briefs" or actor not in self.roster or actor in self.briefs:
            raise PermissionError("One separate brief per justice after successful tally")
        author = self.result["author"]
        answer = self.ballots[actor]["answer"]
        expected = {"winning"} if actor == author else ({"abstention"} if answer is None else
                   {"concurrence", "mixed"} if answer == self.result["answer"] else {"dissent", "mixed"})
        if self.ballot_policy == NO_SELF_RUNOFF and actor != author:
            expected.add("separate")
        if kind not in expected or (actor != author and author not in self.briefs):
            raise ValueError("Winning author briefs first; separate brief must match ballot")
        self.briefs[actor] = kind
        self._event(actor, MAIN_CHAMBER, "brief", dict(kind=kind, text=body))
        if set(self.briefs) == set(self.roster):
            self.phase = "closed"
            self._event("coordinator", MAIN_CHAMBER, "phase", "closed; filing receipts still required")

    def export(self, credential, directory):
        self._admin(credential)
        # Directory is a trusted coordinator path, never a worker-supplied path.
        target = Path(directory)
        target.mkdir(parents=True, exist_ok=False)
        data = json.dumps(dict(mode="instruction-only protocol", phase=self.phase, roster=self.roster,
                               clerks=self.clerks, events=self.events), ensure_ascii=False, indent=2) + "\n"
        (target / "events.json").write_text(data, encoding="utf-8")
        (target / "README.md").write_text(
            "# Exact forum archive\n\nProtocol trial; not a verified sandbox.\n\n" + "\n".join(
                f"## Message {e['id']} — {e['actor']} / {e['kind']}\n\n"
                + "```json\n" + json.dumps(e, ensure_ascii=False, indent=2) + "\n```\n"
                for e in self.events), encoding="utf-8")
        return hashlib.sha256((target / "events.json").read_bytes()).hexdigest()
