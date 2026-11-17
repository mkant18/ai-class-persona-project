# setup-2026-10-19-manual-transport — Manual file transport

Date and timezone: 2026-10-19, America/New_York
Kind: setup
Status: sync pending
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL: https://app.notion.com/p/3fe550ccf4a7814b8aa6cad9d509724c
Last verified sync: 2026-10-19 read-back. Title, parent Process page, SHA-256 lines, and 65-test count matched. The page is a summary; exact source files are the git blobs, not a paste.
Repository and base commit: 646e6722c5ad9a81c9eedf72ba13518b5706de21 on branch `cursor/tap-s2-manual-transport` (worktree). Parent branch `cursor/cross-platform-operator-setup` held the same commit plus an uncommitted red-team Kanban, which this worktree carried forward.

Request and scope: TAP-S2-SPEC and TAP-S2-CLI only. Document and implement coordinator file transport (`export-stage` / `import-stage`) for a synthetic protocol fixture. No secure admission, no `secure-start`, no `BrokerRuntime` gate change, no persona adoption, no real chamber dispatch.

Changes and rationale: Stage 2 of the tool-agnostic plan needs a file path that uses the existing broker and schemas. Manual transport has to stay visibly distinct from Cursor subagents and from secure isolation. Instruction-only remains an explicit Michael choice recorded as `authorization_ref`.

Decisions by Michael versus proposals: Michael is sole author. This session did not adopt personas, assign writers, or authorize a case. `authorization_ref` is a required field when a coordinator sets manifest mode to `instruction-only`; no such authorization was supplied or invented.

## Freshness

`git fetch origin` on 2026-10-19. `HEAD` and `origin/main` (`4073c27`, merge of PR #1 at `ded63f0`) have diverged by one commit each. `git merge --ff-only origin/main` was not possible. Both histories were kept. Work continued on the feature branch, which contains Stage 1 commit `646e672` that `origin/main` does not. No reset, stash, or force-push.

## Exact inputs and artifacts

| Path | SHA-256 | Purpose |
| --- | --- | --- |
| `docs/chamber-manual-transport.md` | `5a7adb819242a67788e11b6d9bf64beb9102a8d65bd022a63c4f31c5280e756d` | Transport contract and negative capability |
| `scripts/chamber_manual.py` | `e656e1c1af9058bced09ed22a39ab4b1745fe4e4a9aba47d93fdc28cffd3c880` | `export-stage`, `import-stage`, `set-mode` |
| `tests/test_chamber_manual.py` | `d2aceb7a3e699ac685d05aa07fffc8ffc5a8bb569a7679459f9332c7fc0fbed1` | Synthetic file fixture |
| `schemas/chamber-run-manifest.schema.json` | `9d710cdada5263b707c38ad63ebe7bce1fb9eb8271f16b23fba10ad7dd304a0d` | Optional `authorization_ref` |

Exact bytes are those files in the publication commit. This record does not re-embed them. Related edits: `docs/chamber-artifacts.md`, `docs/coordinator-guide.md`, `docs/chamber-runtime.md`, `docs/SUMMARY.md`, `docs/orchestration/cards.json`, `docs/orchestration/kanban.md`, `process/SUMMARY.md`.

`schema_version` stays `1.0.0`. `authorization_ref` is optional in the schema so older manifests stay valid. `advance_mode` rejects `instruction-only` when the field is missing or blank.

## Verification

Checks performed and actual results:

- Baseline before this slice: `CHAMBER_SKIP_DOCKER=1 python3 -m unittest discover -s tests -v` → **60 tests OK (skipped=4)**. `python3 -m scripts.project_doctor --profile coordinator --json --tier 0 --quick` → **overall pass**. Blockers unchanged: `secure_admission`, `subagent_isolation`, `instruction_only_default`.
- After the slice: `CHAMBER_SKIP_DOCKER=1 python3 -m unittest discover -s tests -v` → **65 tests OK (skipped=4)**. The five new tests are `tests.test_chamber_manual`.
- `git diff --check` on the worktree diff → clean after removing one trailing-space line in `kanban.md`.

Inherited evidence versus current checks: Docker isolation tests stayed skipped. Secure mode still raises before case creation (`test_broker_still_rejects_instruction_only_open` and the existing secure-mode tests).

Runtime restrictions configured versus observed: No model call, no OAuth, no container, no `secure-start`. Import posts only through `BrokerRuntime` in `protocol` mode. Session tokens are not written into the stage directory.

Limitations, failures, and redactions: Manual import does not prove authorship or tool denial. `origin/main` was not fast-forwarded. Live GitBook was not rendered in this session. Notion read-back is tracked below and is not claimed here until a child URL is filled.

## Filing recovery

Write/read-back result: Summary child created and fetched. Title and hash block matched. Exact module text remains in git.
Pending items and next action: Push the feature branch; do not treat that push as `origin/main` Git Sync. Mirror this record to the Notion parent and read it back. Check the rendered GitBook page separately.

## GitBook filing

GitBook record path (process/setup-2026-10-19-manual-transport.md): `process/setup-2026-10-19-manual-transport.md`
Notion sync: partial (summary read back 2026-10-19; exact source paste not duplicated)
GitBook repository publication: pending (`origin/main` diverged; ff-only refused)
Publication commit and remote branch: `d0c2b0ca844b082b1837a82ebe9b589acadb38a0` on `cursor/tap-s2-manual-transport`. That commit holds the transport files. It is not on `origin/main`. Feature-branch push is recorded separately and is not Git Sync.
Exact archive paths and SHA-256 manifest: table above
Navigation entry in process/SUMMARY.md: added 2026-10-19
Live GitBook verification: pending
Verified site URL and check date (if available): not checked. Site previously recorded at https://mk-hls.gitbook.io/mk-hls-docs ; that discovery does not verify this record.
Destination-specific failures and recovery action: none yet. Feature-branch publication is not the Git Sync route.

## Board

Moved to **done** in both `docs/orchestration/cards.json` and `docs/orchestration/kanban.md`: `TAP-S2-SPEC`, `TAP-S2-CLI`, `TAP-S2`.

Unchanged blockers: `TAP-S5` and `TAP-S7-SECURE` remain `secure_admission`. `TAP-CASE-PREREQS` remains `michael_case_prerequisites`.

Next assignable work already on the board: `TAP-S4-RECONCILE`, `TAP-S6a`. `TAP-S3` stays backlog until reconcile is done.
