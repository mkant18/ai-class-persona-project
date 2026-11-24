import os
import json
import io
import subprocess
import sys
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

from scripts.runtime_retention import (
    PROTECT_DAYS,
    QUARANTINE_DIR,
    apply_plan,
    build_plan,
    classify,
    main,
    scan,
)

DAY = 86400


def make_store(root, name, age_days):
    path = os.path.join(root, name)
    os.makedirs(path)
    marker = os.path.join(path, "receipt.json")
    with open(marker, "w", encoding="utf-8") as handle:
        handle.write('{"status":"complete"}')
    mtime = time.time() - age_days * DAY
    os.utime(path, (mtime, mtime))
    os.utime(marker, (mtime, mtime))
    return path


class ClassifyTests(unittest.TestCase):
    def test_date_suffixes(self):
        self.assertEqual(classify("isolation-20261117"), "isolation")
        self.assertEqual(classify("gateway-2026-11-17"), "gateway")

    def test_version_suffix(self):
        self.assertEqual(classify("agents-v02"), "agents")
        self.assertEqual(classify("synthetic-v12"), "synthetic")

    def test_hex_suffix(self):
        self.assertEqual(classify("agent-8b2681481c4d5e4e"), "agent")
        self.assertEqual(classify("doctor-verify-8B268148"), "doctor-verify")

    def test_stacked_suffixes(self):
        self.assertEqual(classify("luna-20261117-v02"), "luna")

    def test_all_known_stems(self):
        for stem in ("isolation", "gateway", "synthetic", "agents", "agent",
                     "agent-build", "doctor-verify", "offline-agent-export", "luna"):
            with self.subTest(stem=stem):
                self.assertEqual(classify(f"{stem}-20261117"), stem)

    def test_bare_stem_is_not_classified(self):
        # stem == name means no suffix was stripped; not a versioned receipt
        self.assertIsNone(classify("agent"))
        self.assertIsNone(classify("gateway"))

    def test_unknown_names_are_none(self):
        for name in ("codex-oauth-home", "merge-left", "check-next", "local", ""):
            with self.subTest(name=name):
                self.assertIsNone(classify(name))

    def test_quarantine_is_never_classified(self):
        self.assertIsNone(classify(QUARANTINE_DIR))


class ScanTests(unittest.TestCase):
    def test_scan_skips_quarantine_and_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "gateway-20261110", 10)
            make_store(tmp, QUARANTINE_DIR, 10)
            open(os.path.join(tmp, "local.json"), "w").close()
            stores = scan(tmp)
            names = [s["name"] for s in stores]
            self.assertIn("gateway-20261110", names)
            self.assertNotIn(QUARANTINE_DIR, names)
            self.assertEqual(len(stores), 1)
            self.assertEqual(stores[0]["kind"], "gateway")
            self.assertGreater(stores[0]["size"], 0)


class PlanTests(unittest.TestCase):
    def test_actual_isolation_verification_format_is_settled_only_for_isolation(self):
        with tempfile.TemporaryDirectory() as tmp:
            for family in ('isolation', 'doctor-verify'):
                for suffix, age in (('20261101', 30), ('20261116', 10)):
                    store = Path(tmp) / f'{family}-{suffix}'
                    store.mkdir()
                    marker = store / 'verification.json'
                    marker.write_text(json.dumps({'status': 'passed', 'image_id': 'sha256:fixture',
                                                  'receipts': [], 'ipc_denials': []}))
                    aged = time.time() - age * DAY
                    for path in (store, marker):
                        os.utime(path, (aged, aged))
            stores = scan(tmp)
            self.assertEqual([s['settled'] for s in stores if s['kind'] == 'isolation'], [True, True])
            self.assertEqual([s['settled'] for s in stores if s['kind'] == 'doctor-verify'], [False, False])
            plan = build_plan(stores, PROTECT_DAYS * DAY)
            self.assertEqual(len(plan), 1)
            self.assertEqual(len(apply_plan(tmp, plan)), 1)

    def test_partial_isolation_verification_is_retained(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp) / 'isolation-20261101'
            store.mkdir()
            marker = store / 'verification.json'
            for report in ({'status': 'running', 'image_id': 'fixture', 'receipts': []},
                           {'status': 'passed'},
                           {'protocol': 'passed', 'recovery': 'passed'}):
                marker.write_text(json.dumps(report))
                self.assertFalse(scan(tmp)[0]['settled'])
            doctor = Path(tmp) / 'doctor-verify-20261101'
            doctor.mkdir()
            (doctor / 'verification.json').write_text('{"protocol":"passed","recovery":"passed"}')
            self.assertTrue(next(s for s in scan(tmp) if s['kind'] == 'doctor-verify')['settled'])

    def test_missing_or_running_completion_is_retained(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, "gateway-20261101", 30))
            make_store(tmp, "gateway-20261116", 1)
            (old / "receipt.json").write_text('{}')
            self.assertEqual(build_plan(scan(tmp), PROTECT_DAYS * DAY), [])
            (old / "receipt.json").write_text('{"status":"complete"}')
            (old / "status.json").write_text('{"state":"running"}')
            self.assertEqual(build_plan(scan(tmp), PROTECT_DAYS * DAY), [])

    def test_older_members_become_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "isolation-20261101", 16)
            make_store(tmp, "isolation-20261110", 5)
            make_store(tmp, "isolation-20261116", 1)
            stores = scan(tmp)
            plan = build_plan(stores, PROTECT_DAYS * DAY)
            self.assertEqual(len(plan), 2)
            by_name = {item["store"]["name"]: item for item in plan}
            oldest = by_name["isolation-20261101"]
            middle = by_name["isolation-20261110"]
            self.assertFalse(oldest["protected"])
            self.assertTrue(middle["protected"])
            self.assertEqual(oldest["keep"]["name"], "isolation-20261116")
            self.assertEqual(middle["keep"]["name"], "isolation-20261116")

    def test_single_of_kind_has_no_plan_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "synthetic-20261101", 30)
            self.assertEqual(build_plan(scan(tmp), PROTECT_DAYS * DAY), [])

    def test_unclassified_never_planned(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "codex-oauth-home", 30)
            make_store(tmp, "codex-backup", 60)
            self.assertEqual(build_plan(scan(tmp), PROTECT_DAYS * DAY), [])

    def test_recent_nested_write_protects_old_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, "gateway-20261101", 30))
            make_store(tmp, "gateway-20261116", 1)
            (old / "receipt.json").write_text('{"status":"complete"}')
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            self.assertFalse(any(not item["protected"] and item["store"]["path"] == str(old)
                                 for item in plan))


class ApplyTests(unittest.TestCase):
    @unittest.skipUnless(os.name == 'nt', 'Windows lock sharing regression')
    def test_windows_idle_owner_files_move_and_current_writers_stay_blocked(self):
        import msvcrt
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, 'agents-20261101', 30))
            make_store(tmp, 'agents-20261116', 10)
            locks = [old / name for name in ('runtime.lock', 'supervisor.lock', 'support-state.lock')]
            for lock in locks:
                lock.write_bytes(b'\0')
            aged = time.time() - 30 * DAY
            for path in (old, *locks):
                os.utime(path, (aged, aged))
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            rename = Path.rename
            checked = []

            def check_and_rename(source, target):
                # Internal handles must be closed for Windows rename. These
                # controlled fixtures have no legacy writers; current writers
                # must still fail through their real lifecycle entry points.
                for lock in locks:
                    with lock.open('r+b') as contender:
                        msvcrt.locking(contender.fileno(), msvcrt.LK_NBLCK, 1)
                    checked.append(lock.name)
                code = '''
import sys
from pathlib import Path
from scripts.chamber_runtime import BrokerRuntime
from scripts.agent_supervisor import Supervisor
from scripts.support_agents import SupportStore
p = Path(sys.argv[1])
blocked = 0
for create in (lambda: BrokerRuntime(p, ["a", "b"], {"a-clerk": "a", "b-clerk": "b"},
                                    "Synthetic retention race", mode="protocol"),
               lambda: Supervisor(p, None, None)):
    try:
        owner = create()
    except RuntimeError as exc:
        if "undergoing retention" not in str(exc):
            raise
        blocked += 1
    else:
        owner.close()
try:
    with SupportStore(p)._transaction():
        pass
except OSError:
    blocked += 1
print(blocked)
sys.exit(0 if blocked == 3 else 1)
'''
                result = subprocess.run([sys.executable, '-c', code, str(source)],
                                        capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertEqual(result.stdout.strip(), '3')
                return rename(source, target)

            retained = []
            with patch.object(Path, 'rename', check_and_rename):
                moved = apply_plan(tmp, plan, retained=retained, writers_stopped=True)
            self.assertEqual(checked, [lock.name for lock in locks])
            self.assertEqual(len(moved), 1, retained)
            self.assertFalse(old.exists())
            for lock in locks:
                self.assertEqual((Path(moved[0][1]) / lock.name).read_bytes(), b'\0')

    @unittest.skipUnless(os.name == 'nt', 'Windows quiescence boundary')
    def test_windows_lock_bearing_store_requires_explicit_quiescence(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, 'agents-20261101', 30))
            make_store(tmp, 'agents-20261116', 10)
            lock = old / 'runtime.lock'
            lock.write_bytes(b'\0')
            aged = time.time() - 30 * DAY
            for path in (old, lock):
                os.utime(path, (aged, aged))
            retained = []
            self.assertEqual(apply_plan(tmp, build_plan(scan(tmp), PROTECT_DAYS * DAY), retained=retained), [])
            self.assertIn('--writers-stopped', retained[0][1])
            self.assertTrue(old.exists())

    def test_failed_supervisor_constructor_releases_both_ownership_locks(self):
        from scripts.agent_supervisor import Supervisor
        with tempfile.TemporaryDirectory() as tmp:
            failed = Supervisor.__new__(Supervisor)
            try:
                with self.assertRaises(ValueError):
                    failed.__init__(tmp, None, None, budget={})
                valid = Supervisor(tmp, None, None)
                valid.close()
            finally:
                failed.close()

    @unittest.skipUnless(os.name == 'nt', 'Windows owner initialization flush')
    def test_failed_owner_flush_and_close_preserve_error_and_release_lifecycle(self):
        from scripts.chamber_runtime import BrokerRuntime
        from scripts.agent_supervisor import Supervisor
        from scripts.runtime_ownership import acquire_lifecycle

        class FailedOwner:
            def __init__(self, stream):
                self.stream = stream

            def __getattr__(self, name):
                return getattr(self.stream, name)

            def flush(self):
                raise OSError('injected owner flush failure')

            def close(self):
                self.stream.close()
                raise OSError('injected owner close failure')

        for owner_type, filename in ((BrokerRuntime, 'runtime.lock'), (Supervisor, 'supervisor.lock')):
            with self.subTest(owner=owner_type.__name__), tempfile.TemporaryDirectory() as tmp:
                target = Path(tmp)
                failed = owner_type.__new__(owner_type)
                open_file = Path.open

                def injected_open(path, *args, **kwargs):
                    stream = open_file(path, *args, **kwargs)
                    return FailedOwner(stream) if path == target / filename else stream

                try:
                    with patch.object(Path, 'open', injected_open):
                        with self.assertRaisesRegex(OSError, 'injected owner flush failure'):
                            if owner_type is BrokerRuntime:
                                failed.__init__(target, ['a', 'b'], {}, 'fixture', mode='protocol')
                            else:
                                failed.__init__(target, None, None)
                    # Keep the failed object alive while proving neither lock leaked.
                    with acquire_lifecycle(target / filename):
                        pass
                    import msvcrt
                    with (target / filename).open('r+b') as handle:
                        msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                finally:
                    failed._owner_file = None
                    failed.close()

    def test_registry_reparse_ancestor_fails_before_creating_directory(self):
        from scripts import runtime_ownership
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            outside = base / 'outside'
            outside.mkdir()
            link = base / 'linked'
            try:
                link.symlink_to(outside, target_is_directory=True)
            except OSError as exc:
                self.skipTest(f'Symlink creation unavailable: {exc}')
            with patch.object(runtime_ownership, 'REGISTRY', link / '_ownership'):
                with self.assertRaises(OSError):
                    runtime_ownership.acquire_lifecycle(base / 'runtime.lock')
            self.assertFalse((outside / '_ownership').exists())

    def test_cli_reports_retained_candidate_when_rename_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, 'gateway-20261101', 30))
            make_store(tmp, 'gateway-20261116', 10)
            output = io.StringIO()
            with patch.object(Path, 'rename', side_effect=PermissionError('fixture denied')), redirect_stdout(output):
                main(['--root', tmp, '--apply'])
            self.assertIn('retained: gateway-20261101', output.getvalue())
            self.assertIn('fixture denied', output.getvalue())
            self.assertTrue(old.exists())

    def test_keeper_changed_since_plan_retains_the_older_completion(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, "gateway-20261101", 30))
            newer = Path(make_store(tmp, "gateway-20261116", 1))
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            (newer / "status.json").write_text('{"state":"running"}')
            self.assertEqual(apply_plan(tmp, plan), [])
            self.assertTrue(old.exists())

    def test_active_broker_lock_blocks_a_stale_plan(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, "gateway-20261101", 30))
            make_store(tmp, "gateway-20261116", 1)
            lock = old / "runtime.lock"
            lock.write_bytes(b'\0')
            aged = time.time() - 30 * DAY
            for path in (old, lock):
                os.utime(path, (aged, aged))
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            self.assertEqual(len(plan), 1)
            with lock.open('r+b') as owner:
                if os.name == 'nt':
                    import msvcrt
                    msvcrt.locking(owner.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(owner.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                self.assertEqual(apply_plan(tmp, plan, writers_stopped=True), [])
                self.assertTrue(old.exists())

    def test_unsafe_quarantine_link_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "gateway-20261101", 30)
            make_store(tmp, "gateway-20261116", 1)
            outside = Path(tmp) / "outside"
            outside.mkdir()
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            quarantine = Path(tmp) / QUARANTINE_DIR
            try:
                quarantine.symlink_to(outside, target_is_directory=True)
            except OSError as exc:
                self.skipTest(f'Symlink creation unavailable: {exc}')
            with self.assertRaises(ValueError):
                apply_plan(tmp, plan)
            self.assertTrue((Path(tmp) / "gateway-20261101").exists())

    def test_forged_plan_cannot_move_a_path_outside_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / 'root'
            root.mkdir()
            make_store(root, "gateway-20261101", 30)
            make_store(root, "gateway-20261116", 1)
            outside = Path(make_store(tmp, "gateway-20261101", 30))
            plan = build_plan(scan(root), PROTECT_DAYS * DAY)
            plan[0]['store']['path'] = str(outside)
            with self.assertRaises(ValueError):
                apply_plan(root, plan)
            self.assertTrue(outside.exists())

    def test_apply_rechecks_activity_after_plan(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = Path(make_store(tmp, "gateway-20261101", 30))
            make_store(tmp, "gateway-20261116", 1)
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            (old / "receipt.json").write_text('{"status":"complete"}')
            self.assertEqual(apply_plan(tmp, plan), [])
            self.assertTrue(old.exists())

    def test_apply_moves_only_eligible_older_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "gateway-20261101", 30)
            make_store(tmp, "gateway-20261116", 1)
            make_store(tmp, "agents-20261105", 2)   # single of kind: kept
            make_store(tmp, "codex-old", 90)        # unclassified: left alone

            rc = main(["--root", tmp, "--apply"])
            self.assertEqual(rc, 0)

            quarantine = os.path.join(tmp, QUARANTINE_DIR)
            self.assertFalse(os.path.exists(os.path.join(tmp, "gateway-20261101")))
            self.assertTrue(os.path.exists(os.path.join(quarantine, "gateway-20261101")))
            self.assertTrue(os.path.exists(os.path.join(tmp, "gateway-20261116")))
            self.assertTrue(os.path.exists(os.path.join(tmp, "agents-20261105")))
            self.assertFalse(os.path.exists(os.path.join(quarantine, "agents-20261105")))
            self.assertTrue(os.path.exists(os.path.join(tmp, "codex-old")))
            # moved store contents survive the move; nothing is deleted
            self.assertTrue(os.path.exists(os.path.join(quarantine, "gateway-20261101", "receipt.json")))

    def test_dry_run_moves_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "gateway-20261101", 30)
            make_store(tmp, "gateway-20261116", 1)
            rc = main(["--root", tmp])
            self.assertEqual(rc, 0)
            self.assertFalse(os.path.exists(os.path.join(tmp, QUARANTINE_DIR)))
            self.assertTrue(os.path.exists(os.path.join(tmp, "gateway-20261101")))

    def test_apply_with_nothing_eligible(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "gateway-20261116", 1)
            rc = main(["--root", tmp, "--apply"])
            self.assertEqual(rc, 0)

    def test_apply_plan_name_collision_gets_timestamp_suffix(self):
        with tempfile.TemporaryDirectory() as tmp:
            make_store(tmp, "gateway-20261101", 30)
            make_store(tmp, "gateway-20261116", 1)
            existing = os.path.join(tmp, QUARANTINE_DIR, "gateway-20261101")
            os.makedirs(existing)
            plan = build_plan(scan(tmp), PROTECT_DAYS * DAY)
            moved = apply_plan(tmp, plan)
            self.assertEqual(len(moved), 1)
            name, dest = moved[0]
            self.assertNotEqual(dest, os.path.join(tmp, QUARANTINE_DIR, name))
            self.assertTrue(os.path.exists(dest))


if __name__ == "__main__":
    unittest.main()
