# GitBook project metadata v0.1

Effective: 2026-10-14, America/New_York. Scope: this repository only.

Michael designated GitBook as the primary reference for process, requirements, recorded decisions and project metadata. Repository Markdown mapped by `gitbook-docs.yaml` is its versioned backing content. Notion remains the required archival mirror; historical entries do not override current requirements or imply persona adoption. Direct instructions from Michael and applicable runtime rules still govern. Preserve conflicts and resolve them explicitly instead of silently choosing the newest timestamp.

## Read before work

At each coordinator task start, fetch `origin`, inspect `HEAD...origin/main` and working changes, then integrate incoming changes with `git merge --ff-only origin/main` only when existing work will remain intact. On divergence or overlapping local changes, keep both versions and record the conflict; do not reset, stash others' work, force-push or continue work that depends on unresolved requirements.

Read this page, the workflow index, relevant current method documents and process records from the refreshed backing repository. Cite paths and commit IDs when using metadata. Read the authenticated rendered GitBook pages when their URL and access are available, recording URL, time and comparison with backing content. Until then, label reads as repository-backed, with live freshness unverified. Git Sync configuration alone does not prove bidirectional synchronization or rendered freshness.

Repeat the fetch and relevant read before freezing persona dispatches and before publication. A new remote requirement changes dependent work only after reconciliation. Blind drafting personas receive only their frozen packet and one card; they never pull metadata, access GitBook or publish results.

## Write after changes

Update the canonical method/requirement page when behavior changes; a process record alone does not update the current operating instructions. Freeze exact inputs, outputs and changed artifacts, file the matching stable-ID record in Notion and `process/`, and maintain navigation using [filing and recovery](notion-process.md).

Stage only completed files attributable to the current task. Run `git diff --check`, commit, push the established `origin/main` Git Sync route, and check the remote contains the publication commit and affected files. A rejected push requires a fresh fetch and safe reconciliation, never a force-push. Keep unrelated work and incomplete rounds untouched.

Maintain separate receipt statuses for Notion read-back, GitBook repository publication and rendered GitBook verification. Read affected rendered pages and navigation before marking live verification complete. Failures retain exact local contents and pending recovery actions. Reconcile pending receipts on the next coordinator run.

## Recurring checks

An hourly Codex heartbeat attached to the setup chat checks incoming metadata and pending filing, using the same rules. Task-boundary reads and writes remain mandatory between checks. The heartbeat is scheduled follow-up work, not a continuous filesystem watcher; future runs depend on the app scheduler, host and access being available. Remain quiet when unchanged; notify on meaningful requirements changes, completed pending filing, failures or required action. Do not auto-publish unattributed local edits or adopt proposed personas.

Rendered GitBook site: https://mk-hls.gitbook.io/mk-hls-docs. Process records: https://mk-hls.gitbook.io/mk-hls-docs/process/records. Discovered from GitHub commit status target URLs and read in the browser on 2026-10-15 (America/New_York). The published reader is accessible in this session; the GitBook administration app requires sign-in. Verify each new publication using its GitHub GitBook checks and the affected rendered pages; discovery of the site URL does not verify later changes automatically.
