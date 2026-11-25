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

25 November 2026 update: Michael explicitly authorized public publication, then required no paid features and a permanent free route even if sign-in is needed. Following the earlier Publish & start trial click and URL-policy interruption, a delegated browser check confirmed publication and changed the site to **Basic / Free**. Site overview showed Published/Public and Git Sync Synced; signed-in content survived. The remaining organization trial is scheduled to cancel on 2 December 2026 according to Stripe, which showed $0 due and no payment method; GitBook's app still displayed a conflicting $288 next invoice. No purchase, payment or membership change occurred. Public sections are hidden by the Basic downgrade; public navigation completeness is unverified. Use [the reading and storage guide](reading-and-storage.md) and [verification record](../process/setup-2026-11-25-hiring-cycle/free-reading-verification.md). Continue the established Git Sync route without upgrades; use GitHub Markdown/local files for a full index independent of trial features. This update supersedes the earlier dated access boundary below; historical records remain unchanged.

An hourly Codex heartbeat attached to the setup chat checks incoming metadata and pending filing, using the same rules. Task-boundary reads and writes remain mandatory between checks. The heartbeat is scheduled follow-up work, not a continuous filesystem watcher; future runs depend on the app scheduler, host and access being available. Remain quiet when unchanged; notify on meaningful requirements changes, completed pending filing, failures or required action. Do not auto-publish unattributed local edits or adopt proposed personas.

Verified 2026-11-25 (America/New_York): GitBook reports Git Sync as Synced against `mkant18/ai-class-persona-project`, branch `main`. Signed-in browser inspection confirmed the three-query rerun record and the latest brief-position repair, including the successful 90-stage hiring hearing. The site itself is **Not published**, with audience **Public**. The former reader URL https://mk-hls.gitbook.io/mk-hls-docs/process/records redirects to an invalid administration route; it is not a working published reader. Do not infer sync failure from this redirect or from absent GitHub checks.

Working signed-in links: [Process records](https://app.gitbook.com/o/q338xhw88Tm0prhBXHlK/s/spYe5MomsY19s8rgebdP/), [Workflow and methods](https://app.gitbook.com/o/q338xhw88Tm0prhBXHlK/s/es99fTzhYYrhRQqm3UV9/), and [latest brief-position repair](https://app.gitbook.com/o/q338xhw88Tm0prhBXHlK/sites/site_5unCR/s/spYe5MomsY19s8rgebdP/revision-2026-11-24-brief-position-gateway-diagnostics). See [verification record](../process/verification-2026-11-25-gitbook-access.md). GitHub publication, GitBook signed-in content verification and public-site publication are separate outcomes. Publishing the currently unpublished site would expand access publicly and requires Michael's explicit confirmation. No audience or publication setting was changed during verification.
