# revision-2026-11-17-full-briefs-and-run-archive — Full-brief policy and run archive/clear system

Date and timezone: 2026-11-17 19:38 EST
Kind: revision
Status: sync pending
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL:
Last verified sync:
Repository and base commit: 09cf470bfe5b9434557917b7cc7bd7bc2d87253a
Request and scope: Michael asked for (1) a system that stores run process docs/results on the hosted system and then clears local storage, (2) full briefs from every justice IN ADDITION to the vote explanation, (3) a better way to save and view process records.
Changes and rationale: scripts/archive_run.py (new): archive finished runs to process/runs/<id>/ with ARCHIVE.json hashes, report.md (vote explanations and every brief in full), process-record.md; commit, fast-forward, push; verify bytes on origin; move local run to _quarantine; purge after grace. scripts/chamber_ask.py: winning-brief cap 7,000 to 20,000 chars, separate/deadlock briefs 3,500 to 10,000; briefs below 50% of cap fail format validation (one retry, then fail closed); brief prompts no longer say 'not a full essay'; result.json records per-justice filings (ballot explanation chars, brief chars) and the run fails if any justice lacks either. Ballot caps (2,400) and all other stage caps unchanged. Enforcement sits in chamber_ask's output validation, not the shared Forum, so synthetic/agent paths and frozen fixtures are unaffected.
Decisions by Michael versus proposals: Michael chose (2026-11-17): caps about 3x; code check plus required sections; quarantine then delete; private GitHub then GitBook Git Sync; auto-generated process record plus nicer viewing. The 50% floor value and 7-day grace are proposals pending his review.

## Exact inputs and artifacts

For each input, prompt, output, or changed file: path or source ID, version/SHA-256, purpose, and full exact content in a fenced block or verified linked child/attachment. Include the manifest when split across pages. Label summaries explicitly; they do not substitute for exact contents.

## Verification

Checks performed and actual results: full unittest suite 248 tests OK (4 Docker skips); chamber_ask --self-test passed (fake gateway, no model call); new tests cover short-brief rejection, per-justice filings, and archive/push/verify/quarantine/purge against a temporary bare remote.
Inherited evidence versus current checks:
Runtime restrictions configured versus observed:
Limitations, failures, and redactions: no live model run has used the new caps yet; model compliance with the 5,000-char floor is untested. ask-002 predates the policy (briefs about 350 words). ask-001 was an aborted placeholder run, deletion pending operator approval. Notion read-back and live GitBook rendering unverified.

## Filing recovery

Write/read-back result:
Pending items and next action:

## GitBook filing

GitBook record path (process/revision-2026-11-17-full-briefs-and-run-archive.md):
Notion sync: pending / verified
GitBook repository publication: pending / published
Publication commit and remote branch:
Exact archive paths and SHA-256 manifest:
Navigation entry in process/SUMMARY.md:
Live GitBook verification: pending / verified / unavailable
Verified site URL and check date (if available):
Destination-specific failures and recovery action:

Record content and artifact versions are frozen separately from filing receipts; do not embed the record inside itself. Receipts reference the frozen record and publication commit without recursive re-archiving.
