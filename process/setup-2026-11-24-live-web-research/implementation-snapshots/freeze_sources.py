"""Preserve canonical-LF source bytes pinned by four immutable live manifests.

No model calls. Reads only live-run.json, source files and Git objects. Does not
modify run artifacts. Existing blobs must already match their content address.
Run from any directory; --verify-only checks retained blobs without Git or runs.
"""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUNS = (
    "live-84ed06ae368d469bbedc33452a945f0e",
    "live-e4ce27cbc5c5ddc94ae8bc5e1fc3660b",
    "live-fadff181ea7d5ae5735390e719fa39a6",
    "live-6dc27c72c4b643ad276b554ef62aac40",
)
REFS = ("9bc743a", "b3790a2", "4f75c55")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(data):
    return data.replace(b"\r\n", b"\n")


def git_bytes(ref, path):
    result = subprocess.run(
        ["git", "show", f"{ref}:{path}"], cwd=ROOT, capture_output=True,
    )
    return canonical(result.stdout) if result.returncode == 0 else None


def reconstruct_initial(data):
    """Reverse known uncommitted changes; acceptance still requires exact hash."""
    text = data.decode("utf-8")
    changes = (
        ('"body_bytes": 2048', '"body_bytes": 1536'),
        ("live-text-bounds-v2", "live-text-bounds-v1"),
        ("target 120 words", "target 150 words"),
        ('"2048 UTF-8 bytes in body.', '"1536 UTF-8 bytes in body.'),
        ("Briefs: target 500 words", "Briefs: target 600 words"),
    )
    for before, after in changes:
        if text.count(before) != 1:
            raise ValueError(f"Reconstruction precondition failed: {before}")
        text = text.replace(before, after)
    start = text.index('            "registry_context": {\n')
    end = text.index('            "live_output_policy":', start)
    return (text[:start] + text[end:]).encode("utf-8")


def validate_source_path(path):
    value = PurePosixPath(path)
    if (value.is_absolute() or ".." in value.parts or "\\" in path or ":" in path
            or value.parts[0] not in {"scripts", "agents", "workflows", "personas"}
            or value.suffix not in {".py", ".json", ".md"}):
        raise ValueError(f"Unexpected source path: {path}")


def verify(index):
    keys = [(entry["run"], entry["path"]) for entry in index["entries"]]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate run/path entries")
    expected_counts = {item["run"]: item["source_count"] for item in index["manifests"]}
    actual_counts = {}
    for entry in index["entries"]:
        validate_source_path(entry["path"])
        if not re.fullmatch(r"[0-9a-f]{64}", entry["sha256"]):
            raise ValueError("Invalid source hash")
        actual_counts[entry["run"]] = actual_counts.get(entry["run"], 0) + 1
        if entry["blob"] != f"blobs/{entry['sha256']}.txt":
            raise ValueError("Unexpected blob locator")
        data = (HERE / entry["blob"]).read_bytes()
        if data != canonical(data) or digest(data) != entry["sha256"]:
            raise ValueError(f"Blob hash mismatch: {entry['blob']}")
    if index["missing"]:
        raise ValueError(f"Unpreserved source versions: {index['missing']}")
    if actual_counts != expected_counts:
        raise ValueError("Preserved source counts differ from manifests")
    print(f"Verified {len(index['entries'])} run/path entries; "
          f"{len({entry['sha256'] for entry in index['entries']})} unique blobs; "
          "0 missing source versions.")


def freeze():
    entries, missing, manifests, matched, candidates = [], [], [], {}, {}
    full_refs = {
        ref: subprocess.check_output(
            ["git", "rev-parse", ref], cwd=ROOT, text=True,
        ).strip() for ref in REFS
    }
    (HERE / "blobs").mkdir(exist_ok=True)
    for run in RUNS:
        manifest_path = Path(".chamber-runtime/research-desk/runs") / run / "live-run.json"
        manifest_bytes = (ROOT / manifest_path).read_bytes()
        manifest = json.loads(manifest_bytes)
        manifests.append({"run": run, "path": manifest_path.as_posix(),
                          "sha256_raw": digest(manifest_bytes),
                          "source_count": len(manifest["source_hashes"])})
        for path, expected in sorted(manifest["source_hashes"].items()):
            validate_source_path(path)
            if not re.fullmatch(r"[0-9a-f]{64}", expected):
                raise ValueError("Invalid source hash")
            key = (path, expected)
            if path not in candidates:
                versions = []
                current = ROOT / path
                if current.is_file():
                    versions.append(("current working-tree bytes at preservation", canonical(current.read_bytes())))
                for ref in REFS:
                    data = git_bytes(ref, path)
                    if data is not None:
                        versions.append((f"git:{full_refs[ref]}:{path}", data))
                        if ref == "b3790a2" and path == "scripts/chamber_live.py":
                            versions.append((f"reconstructed from git:{full_refs[ref]}:{path}; "
                                             "freeze_sources.py reconstruct_initial; exact manifest hash matched",
                                             reconstruct_initial(data)))
                candidates[path] = versions
            if key not in matched:
                for origin, data in candidates[path]:
                    if digest(data) == expected:
                        matched[key] = (origin, data)
                        break
            if key not in matched:
                retained = HERE / "blobs" / f"{expected}.txt"
                if retained.is_file():
                    data = retained.read_bytes()
                    if data == canonical(data) and digest(data) == expected:
                        matched[key] = ("previous content-addressed preservation; exact manifest hash reverified", data)
            if key not in matched:
                missing.append({"run": run, "path": path, "sha256": expected})
                continue
            origin, data = matched[key]
            blob = f"blobs/{expected}.txt"
            destination = HERE / blob
            if destination.exists():
                if destination.read_bytes() != data:
                    raise ValueError(f"Existing blob differs: {blob}")
            else:
                with destination.open("xb") as stream:
                    stream.write(data)
            entries.append({"run": run, "path": path, "sha256": expected,
                            "blob": blob, "origin": origin})
    index = {
        "format": "live-implementation-snapshots-v1",
        "canonicalization": "Replace CRLF with LF before SHA-256; preserve all other bytes",
        "scope": "Exact source_hashes inputs from immutable live-run.json only; no journals, credentials or inference",
        "reconstruction": "Only scripts/chamber_live.py initial version reconstructed; accepted only on exact pinned SHA-256",
        "manifests": manifests,
        "entries": entries,
        "missing": missing,
    }
    index_path = HERE / "index.json"
    verify(index)
    index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8", newline="\n")
    receipt = {"status": "passed", "run_count": len(RUNS), "entry_count": len(entries),
               "unique_blob_count": len({entry["sha256"] for entry in entries}),
               "missing_count": len(missing), "index_sha256": digest(index_path.read_bytes()),
               "script_sha256": digest(Path(__file__).read_bytes()),
               "checks": ["Every preserved blob is canonical LF and matches its manifest source hash",
                          "Every run/path is unique and each run has the full manifest source count",
                          "No unresolved source versions", "Original run artifacts were read only"]}
    (HERE / "verification.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    if args.verify_only:
        verify(json.loads((HERE / "index.json").read_text(encoding="utf-8")))
    else:
        freeze()
