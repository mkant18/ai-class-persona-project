# Publication format addendum v0.1

The staged Git whitespace check flagged three intentional two-space Markdown hard breaks in the corrected report and each preserved prior rendering, plus single-space context lines in the exact unified-diff evidence. These are presentation/evidence bytes, not accidental code whitespace. The original v0.1 manifest/ZIP and Notion attachment remain unchanged.

Added scoped `.gitattributes` rules: `whitespace=-blank-at-eol,cr-at-eol` only for generated report.md editions and saved model report versions; `-diff` only for the exact saved implementation-diff-v0.1.patch. Code, test and general document whitespace checks remain enabled. No historical/source text was rewritten. A v0.2 artifact manifest and exact ZIP capture the changed attribute file and this addendum; runtime implementation and test results are unchanged. The full reader archive remains byte-identical.

Notion v0.1 exact read-back succeeded before this formatting-only revision: ZIP 973,769 bytes, SHA-256 0b738d4b321d5ad7a89f70660342d2a1e78021a2130b4081be4008aed24de163, 100 members. A v0.2 attachment/read-back is required for the final source snapshot; neither the old attachment nor old manifest is overwritten.
