from __future__ import annotations

import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from scripts.run_library import load_run


HTML_OUT = ROOT / ".chamber-runtime/run-library/integrated-reader-ask-002-final"
MODEL_OUT = ROOT / ".chamber-runtime/run-library/integrated-model-ask-002-final"
BASELINE = ROOT / "process/setup-2026-11-18-run-library-implementation/preservation-baseline-v0.1.json"
SOURCE = ROOT / "process/runs/ask-002"
COMMIT = "2a0bdf088d9b7ecbcb5a357b56e28e0506cb8d29"


class Text(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.value: list[str] = []

    def handle_data(self, data: str) -> None:
        self.value.append(data)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
baseline_mismatches = [rel for rel, expected in baseline["files"].items() if sha(ROOT / rel) != expected]
assert not baseline_mismatches, baseline_mismatches

model = load_run(SOURCE, source_commit=COMMIT)
edition = json.loads((MODEL_OUT / "edition-manifest.json").read_text(encoding="utf-8"))
assert (MODEL_OUT / "report.md").read_bytes() == (ROOT / "process/run-editions/ask-002/v1/report.md").read_bytes()
assert edition["report_sha256"] == sha(MODEL_OUT / "report.md")
assert edition["source_commit"] == COMMIT

manifest = json.loads((HTML_OUT / "build-manifest.json").read_text(encoding="utf-8"))
assert manifest["source_commit"] == COMMIT
assert len(manifest["source_files_sha256"]["files"]) == 478
assert len(manifest["source_files_sha256"]["generated"]) == 3
for group in manifest["source_files_sha256"].values():
    for rel, expected in group.items():
        assert sha(SOURCE / Path(rel)) == expected, rel
for rel, expected in manifest["rendered_sha256"].items():
    assert sha(HTML_OUT / Path(rel)) == expected, rel
assert len(manifest["rendered_sha256"]) == len(manifest["files"]) == 816
assert len(manifest["source_text_sha256"]) == 302
assert not any("/store/" in f"/{rel}" for rel in manifest["files"])
assert all(rel.endswith((".json", "/index.html")) for rel in manifest["files"] if "/raw/" in f"/{rel}")

print_all = HTML_OUT / "runs/ask-002/print-all.html"
parser = Text()
parser.feed(print_all.read_text(encoding="utf-8"))
printed = "".join(parser.value)
assert model["status"]["question"] in printed
assert "NON-SECURE simulation — not a finding" in printed
assert f"Source commit: {COMMIT}" in printed
assert "Citation appendix" in printed and "Statement locators" in printed
assert all(f"Ballot S{event['id']}" in printed for event in model["ballots"].values())
assert all(f"brief S{event['id']}" in printed for event in model["briefs"].values())

print(json.dumps({
    "protected_baseline_files": len(baseline["files"]),
    "protected_baseline_mismatches": 0,
    "model_hashes": model["integrity"]["source_file_count"] + model["integrity"]["generated_file_count"],
    "model_text_roundtrip": "canonical Markdown bytes match generated model entry point",
    "html_rendered_files_verified": len(manifest["rendered_sha256"]),
    "html_source_text_hashes": len(manifest["source_text_sha256"]),
    "store_paths_in_edition": 0,
    "print_question_warning_commit_event_ids_citation_appendix": "present",
}, indent=2))
