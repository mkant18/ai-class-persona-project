# Notion and GitBook process filing

Destination: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48

GitBook destination: Process records space, `process/` in this repository, mapped by `gitbook-docs.yaml`. Every new task uses both destinations by default, including setup, research, persona creation/revision, writing, discussion rounds, verification, failures and decisions. Historical Notion imports are a separate coverage task.

The coordinator owns all writes. Drafting personas have no Notion or GitBook access and receive no process-page contents or peer outputs during blind rounds.

Chamber-series cases follow chambers.md and templates/chamber-case.md. Archive all private preparation and public stages, including clerk notes, research requests/results, initial thoughts, memoranda, arguments, ballot attempts, abstention decisions, tally and separate briefs. Worker access stays phase-restricted even when coordinator archives content to GitBook. No archive access for workers. Existing numbered blind rounds remain historical.

GitBook is the primary project metadata reference. Follow [freshness and publication](gitbook-metadata.md) before coordinator work, before freezing dispatches and after completed changes. Notion remains a required archival mirror. Repository-backed reads and authenticated live GitBook reads have separate verification statuses.

## Record lifecycle

1. Allocate a stable ID: `setup-YYYY-MM-DD-slug`, `revision-YYYY-MM-DD-slug`, or the next unused `roundNN`. Check local records and destination children to avoid collisions. Title each child `ID — descriptive title`.
2. Freeze inputs locally before dispatch: assignment, evidence packet with full source text and IDs, persona cards and versions, exact dispatched prompts, base Git commit, and runtime settings. Do not overwrite earlier rounds or revisions.
3. Dispatch using prompts/persona-dispatch.md. Supply only one persona card, the common assignment and packet, shared drafting restrictions, and handoff requirements. Record actual agent IDs and history settings centrally. Do not send peer drafts, evaluations, or Notion context into the blind round. Do not launch extra research or filing agents inside a persona round.
4. Collect exact outputs, including Methods. Record failures, interruptions, missing outputs, and any deviations. Keep agent self-reports separate from coordinator observations and enforced restrictions. Record any later feedback as a separate revision.
5. Use templates/round.md or templates/process-document.md. Save a local record under process/ with `sync pending`. Include every created or changed artifact's exact content, path, version or SHA-256, purpose, and verification. A path or hash alone is not an exact-content archive. Large records may use linked child pages or verified attachments; keep a complete manifest.
6. Fetch the destination before writing. Create a child under the established process page; update an existing child for the same stable ID instead of duplicating it. Preserve unrelated content. Use available tool schemas; do not invent database properties.
7. Fetch the saved child and compare its required fields and exact artifact contents. If a write has an uncertain outcome, inspect destination children before retrying. Mark Notion sync verified only after confirmation, and save its page URL and verification date. A changed local record needs another synchronization.
8. Save the matching stable-ID record as `process/<ID>.md` using the record template and readable format in docs/gitbook-structure.md. Keep exact prompts, outputs and artifact contents in the record or versioned linked archive files under `process/`; hashes alone are insufficient. Add a relative link in process/SUMMARY.md. Preserve earlier versions, historical rounds and unrelated records. Do not wait for a Notion import agent to file new work.
9. Check navigation links and exact archive contents; run `git diff --check`. Stage only this task's files, commit and push through the established repository Git Sync route. Check the remote branch contains the publication commit and the record is included. If task files overlap prior working changes, stage only the current change or explicitly document necessary baseline dependencies. Never force-push or include unrelated edits. Keep access aligned with the private project.
10. Track three independent statuses: Notion sync (pending/verified), GitBook repository publication (pending/published), and live GitBook verification (pending/verified/unavailable). Inspect rendered record, navigation, representative code blocks and links when site access exists; only then record the real site URL and verified status. A successful push proves repository publication, not site synchronization. Report an unavailable live check explicitly; never block Notion filing on GitBook access or vice versa.
11. Save destination-specific receipts with record path/hash, Notion URL/read-back date, publication commit/branch and live check result. Freeze record content separately from receipt metadata; do not recursively archive a record inside itself. Filing receipts can reference the already frozen record instead of generating endless new records. Default process filing is complete when Notion read-back and repository publication are confirmed; live verification remains separately reported until observed.

## Failure and recovery

If either destination's access, write, publication or verification fails, retain exact contents locally and record the failure, attempted destination, independent statuses, and next action. Finish filing to the available destination. Report the unavailable destination as pending; implementation may be ready but process filing is incomplete if Notion read-back or repository publication is missing. On the next coordinator run, reconcile pending records and receipts before claiming completion. Never fabricate page URLs or claim an upload succeeded from a local save alone.

## What belongs in the record

Setup/import provenance; persona and protocol revisions; source intake and exclusions; frozen round inputs; independent outputs; verification evidence and limits; Michael's explicit decisions, separately from suggestions. Preserve supplied project material needed for reproducibility. Exclude credentials, tokens, and unrelated private data; document any redaction and its effect on reproducibility.

Task-boundary synchronization is mandatory. An hourly Codex heartbeat checks freshness and pending filing as documented in gitbook-metadata.md; it is not a continuous background sync service. Custom-agent configuration loading and capability enforcement require separate runtime verification.
