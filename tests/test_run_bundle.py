import io
import os
from pathlib import Path
import stat
import tarfile
import tempfile
import unittest

from scripts import run_bundle

FIXTURE_TMP = Path(__file__).resolve().parents[1] / ".chamber-runtime" / "run-library-fixture-tests"


class RunBundleTests(unittest.TestCase):
    def setUp(self):
        FIXTURE_TMP.mkdir(parents=True, exist_ok=True)
        self.tmp = tempfile.TemporaryDirectory(dir=FIXTURE_TMP, prefix="bundle-test-")
        self.root = Path(self.tmp.name)
        self.source = self.root / "source"
        (self.source / "forum").mkdir(parents=True)
        (self.source / "status.json").write_bytes(b'{"state":"complete"}\n')
        (self.source / "forum/events.json").write_bytes(b'{"events":[]}\n')

    def tearDown(self):
        self.tmp.cleanup()

    def test_pack_restore_exact_inventory(self):
        inventory = run_bundle.inventory_tree(self.source)
        bundle = self.root / "evidence.tar.xz"
        meta = run_bundle.pack(self.source, bundle, inventory)
        self.assertEqual(meta["size"], bundle.stat().st_size)
        restored = self.root / "restored"
        self.assertEqual(run_bundle.restore(bundle, restored, inventory), inventory)
        self.assertEqual(run_bundle.inventory_tree(restored), inventory)

    def test_inventory_detects_source_mutation(self):
        inventory = run_bundle.inventory_tree(self.source)
        (self.source / "status.json").write_bytes(b"changed")
        with self.assertRaises(RuntimeError):
            run_bundle.verify_tree(self.source, inventory)

    def test_rejects_noncanonical_paths(self):
        for value in ("../escape", "/absolute", "C:/drive", "a//b", "a/./b", "a\\b", "a/b:stream", "folder/CON.txt", "trailing.", "trailing ", ""):
            with self.subTest(value=value), self.assertRaises(ValueError):
                run_bundle.validate_member_path(value)

    def test_inventory_rejects_symlink(self):
        link = self.source / "link"
        try:
            link.symlink_to(self.source / "status.json")
        except (OSError, NotImplementedError):
            self.skipTest("symlink creation unavailable")
        with self.assertRaises(ValueError):
            run_bundle.inventory_tree(self.source)

    def test_restore_rejects_traversal_symlink_duplicate_and_partial_members(self):
        inventory = run_bundle.inventory_tree(self.source)
        cases = (
            ("../escape", tarfile.REGTYPE),
            ("link", tarfile.SYMTYPE),
            ("status.json", tarfile.REGTYPE),  # duplicated below
        )
        for index, (name, kind) in enumerate(cases):
            bundle = self.root / f"bad-{index}.tar.xz"
            with tarfile.open(bundle, "w:xz") as archive:
                first = tarfile.TarInfo(name)
                first.type = kind
                first.linkname = "status.json" if kind == tarfile.SYMTYPE else ""
                first.size = 0
                archive.addfile(first, io.BytesIO(b""))
                if index == 2:
                    second = tarfile.TarInfo("status.json")
                    second.size = 1
                    archive.addfile(second, io.BytesIO(b"x"))
            with self.subTest(name=name), self.assertRaises((ValueError, RuntimeError)):
                run_bundle.restore(bundle, self.root / f"out-{index}", inventory)

    def test_pack_requires_fresh_destination(self):
        inventory = run_bundle.inventory_tree(self.source)
        target = self.root / "existing.tar.xz"
        target.write_bytes(b"old")
        with self.assertRaises(FileExistsError):
            run_bundle.pack(self.source, target, inventory)

    def test_unpack_hash_tampering_fails(self):
        inventory = run_bundle.inventory_tree(self.source)
        bundle = self.root / "tampered.tar.xz"
        with tarfile.open(bundle, "w:xz") as archive:
            info = tarfile.TarInfo("status.json")
            info.size = 3
            archive.addfile(info, io.BytesIO(b"bad"))
        with self.assertRaises(ValueError):
            run_bundle.restore(bundle, self.root / "out", inventory)


if __name__ == "__main__":
    unittest.main()
