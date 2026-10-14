# Notion process filing

Destination: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48

The coordinator owns all writes. Drafting personas have no Notion access and receive no process-page contents or peer outputs during blind rounds.

## Record lifecycle

1. Allocate a stable ID: `setup-YYYY-MM-DD-slug`, `revision-YYYY-MM-DD-slug`, or the next unused `roundNN`. Check local records and destination children to avoid collisions. Title each child `ID — descriptive title`.
2. Freeze inputs locally before dispatch: assignment, evidence packet with full source text and IDs, persona cards and versions, exact dispatched prompts, base Git commit, and runtime settings. Do not overwrite earlier rounds or revisions.
3. Dispatch using prompts/persona-dispatch.md. Supply only one persona card, the common assignment and packet, shared drafting restrictions, and handoff requirements. Record actual agent IDs and history settings centrally. Do not send peer drafts, evaluations, or Notion context into the blind round. Do not launch extra research or filing agents inside a persona round.
4. Collect exact outputs, including Methods. Record failures, interruptions, missing outputs, and any deviations. Keep agent self-reports separate from coordinator observations and enforced restrictions. Record any later feedback as a separate revision.
5. Use templates/round.md or templates/process-document.md. Save a local record under process/ with `sync pending`. Include every created or changed artifact's exact content, path, version or SHA-256, purpose, and verification. A path or hash alone is not an exact-content archive. Large records may use linked child pages or verified attachments; keep a complete manifest.
6. Fetch the destination before writing. Create a child under the established process page; update an existing child for the same stable ID instead of duplicating it. Preserve unrelated content. Use available tool schemas; do not invent database properties.
7. Fetch the saved child and compare its required fields and exact artifact contents. If a write has an uncertain outcome, inspect destination children before retrying. Mark the local record `synced` only after confirmation, and save its page URL and verification date. A changed local record needs another synchronization.

## Failure and recovery

If access, creation, attachment upload, or read-back fails, retain all exact contents locally and record the failure, attempted destination, and next action. Report `sync pending`; implementation may be ready but process filing is incomplete. On the next coordinator run, reconcile pending records before claiming completion. Never fabricate page URLs or claim an upload succeeded from a local save alone.

## What belongs in the record

Setup/import provenance; persona and protocol revisions; source intake and exclusions; frozen round inputs; independent outputs; verification evidence and limits; Michael's explicit decisions, separately from suggestions. Preserve supplied project material needed for reproducibility. Exclude credentials, tokens, and unrelated private data; document any redaction and its effect on reproducibility.

This is a documented workflow, not an automatic background sync service. Custom-agent configuration loading and capability enforcement require separate runtime verification.
