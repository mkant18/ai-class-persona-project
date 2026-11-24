"""Parse a claim disposition register and print a verification status tally.

Read-only over the register: this script never modifies the input file.
Conservative parsing: only Markdown table rows are read; each row's first
cell is the claim, its middle cells are the evidence/support column and
its last cell is the current disposition. Anything that does not look
like a table row is ignored. Dispositions that cannot be classified
structurally are reported as unparsed, never guessed.

Bucket rules are applied to the disposition text as literal substrings,
first match wins, in this order: rejected, deferred (future decision),
pending human verification, human-verified. Negative markers
("unverified", "not verified") are checked before the positive verified
markers ("verified", "retained") so a negated disposition never counts
as verified. Pending and unparsed items are listed together with their
evidence cell so a verification session has locators in one screen.

Usage:
    python -m scripts.claim_disposition process/chamber01/claim-dispositions.md
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Bucket rules applied to the disposition text, first match wins. Kept
# deliberately literal so the tally never depends on interpretation.
# Negative markers guard the verified bucket: they are checked before the
# positive ones so negated dispositions never count as verified.
REJECTED_MARKERS = ("rejected",)
DEFERRED_MARKERS = ("future decision",)
PENDING_MARKERS = ("pending",)
NEGATIVE_MARKERS = ("unverified", "not verified")
VERIFIED_MARKERS = ("verified", "retained")


def parse_rows(text: str) -> list[tuple[str, str, str]]:
    rows = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|") or not stripped.endswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if all(set(cell) <= {"-", ":", " "} for cell in cells):
            continue  # Markdown separator row
        claim, disposition = cells[0], cells[-1]
        if claim.lower() == "claim or proposal":
            continue  # header row
        evidence = " | ".join(cells[1:-1])
        rows.append((claim, evidence, disposition))
    return rows


def classify(disposition: str) -> str:
    lowered = disposition.lower()
    if any(marker in lowered for marker in REJECTED_MARKERS):
        return "rejected"
    if any(marker in lowered for marker in DEFERRED_MARKERS):
        return "deferred (future decision)"
    if any(marker in lowered for marker in PENDING_MARKERS):
        return "pending human verification"
    verified = any(marker in lowered for marker in VERIFIED_MARKERS)
    negated = any(marker in lowered for marker in NEGATIVE_MARKERS)
    if verified and not negated:
        return "human-verified"
    return "unparsed"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("register", help="Path to the claim-dispositions.md register")
    args = parser.parse_args()
    path = Path(args.register)
    if not path.is_file():
        print(f"Register not found: {path}", file=sys.stderr)
        raise SystemExit(1)
    rows = parse_rows(path.read_text(encoding="utf-8"))

    state_counts: dict[str, int] = {}
    buckets: dict[str, int] = {}
    pending_items: list[tuple[str, str, str]] = []
    deferred_items: list[tuple[str, str, str]] = []
    unparsed: list[tuple[str, str, str]] = []
    for claim, evidence, disposition in rows:
        state_counts[disposition] = state_counts.get(disposition, 0) + 1
        bucket = classify(disposition)
        buckets[bucket] = buckets.get(bucket, 0) + 1
        if bucket == "pending human verification":
            pending_items.append((claim, evidence, disposition))
        elif bucket == "deferred (future decision)":
            deferred_items.append((claim, evidence, disposition))
        elif bucket == "unparsed":
            unparsed.append((claim, evidence, disposition))

    verified = buckets.get("human-verified", 0)
    print(f"Register: {path}")
    print(f"Entries parsed: {len(rows)}")
    print()
    print("Verification status (bucketed):")
    for bucket in sorted(buckets, key=lambda b: -buckets[b]):
        print(f"  {bucket}: {buckets[bucket]}")
    if "human-verified" not in buckets:
        print("  human-verified: 0")
    print()
    print("Per disposition state:")
    for state, count in sorted(state_counts.items(), key=lambda item: (-item[1], item[0])):
        print(f"  [{count}] {state}")
    print()
    print(f"Pending human verification ({len(pending_items)}):")
    for claim, evidence, disposition in pending_items:
        print(f"  - {claim}  ->  {disposition}")
        print(f"      evidence: {evidence}")
    if deferred_items:
        print()
        print(f"Deferred / future decision ({len(deferred_items)}):")
        for claim, evidence, disposition in deferred_items:
            print(f"  - {claim}  ->  {disposition}")
            print(f"      evidence: {evidence}")
    if unparsed:
        print()
        print(f"Unparsed dispositions ({len(unparsed)}):")
        for claim, evidence, disposition in unparsed:
            print(f"  - {claim}  ->  {disposition}")
            print(f"      evidence: {evidence}")
    print()
    print(f"Summary: {verified} of {len(rows)} entries human-verified; "
          f"{len(pending_items) + len(deferred_items)} awaiting Michael.")


if __name__ == "__main__":
    main()
