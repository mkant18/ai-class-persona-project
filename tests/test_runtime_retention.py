import os
from pathlib import Path
import tempfile
import time
import unittest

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
        handle.write("{}")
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


class ApplyTests(unittest.TestCase):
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
