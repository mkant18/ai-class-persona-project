# verification-2026-11-25-gitbook-access — GitBook sync verified and unpublished reader diagnosed

Date and timezone: 25 November 2026, America/New_York.
Kind: verification and documentation correction.
Status: browser verification complete; publication receipts recorded separately.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository and base commit: main, 8240f5d; fresh origin fetch showed zero divergence and initially clean working tree.
Request and scope: Michael asked where records are saved and whether GitBook still updates, then said “Please do, yes” to follow-up verification.

## Findings and decisions

GitBook's authenticated site overview reports “Not published”, audience “Public” and Git Sync “Synced”. Its Git Sync setup links to https://github.com/mkant18/ai-class-persona-project/tree/main and maps Workflow and methods to ./docs and Process records to ./process, consistent with repository configuration. The latest commit had no GitHub check runs or commit statuses; this absence did not establish a sync failure.

The old reader https://mk-hls.gitbook.io/mk-hls-docs/process/records redirects to an administration route ending /sites/site_5unCR/process/records, which displays Site not found. Navigating to the real site overview succeeds. The site exists but is unpublished.

Authenticated Process records rendered the three-query rerun, including AI-proficiency and Cravath results and the preserved unknown hiring attempt. The latest repair page rendered the corrected separate-brief behavior, live-be5b33a12b3d77cb1730016dc8d96265, 90 accepted stages in 90 attempts, six Truth Defenders votes and eight neutral separate briefs. This confirms current content reached GitBook. It does not verify every archive download or public reader publication.

No sync reset, direction change, permission change or publication action was performed. Setup displayed “Content in GitBook will replace content in GitHub”; the Sync button was not used. Publishing with the observed Public audience would expose the site publicly and remains a separate decision requiring explicit confirmation. No source/claim disposition changed.

## Working viewing links

- [Process records, signed in](https://app.gitbook.com/o/q338xhw88Tm0prhBXHlK/s/spYe5MomsY19s8rgebdP/)
- [Workflow and methods, configured destination](https://app.gitbook.com/o/q338xhw88Tm0prhBXHlK/s/es99fTzhYYrhRQqm3UV9/)
- [Latest repair, browser verified](https://app.gitbook.com/o/q338xhw88Tm0prhBXHlK/sites/site_5unCR/s/spYe5MomsY19s8rgebdP/revision-2026-11-24-brief-position-gateway-diagnostics)

The Process records link initially opens the first record, currently the three-query rerun; use its page navigation to select another record. These are authenticated GitBook links, not a public reader.

## Exact inputs and artifacts

User instruction and observed labels/URLs above are the task evidence; statements are coordinator summaries of browser accessibility output. Updated docs/gitbook-metadata.md removes the stale assertion of current public-reader access, supplies working signed-in links and distinguishes sync from publication. process/SUMMARY.md adds this record. task-state.md records the current milestone. evidence.json preserves exact UTF-8 contents and SHA-256 hashes of these four changed Markdown files for archival read-back. No credentials, cookies, unrelated browser content or tokens are retained.

## Verification

Fresh git fetch: HEAD...origin/main = 0 0. Authenticated Chrome inspection observed the connection, configured repository/branch, audience, publication status, navigation and latest rendered substantive record. A first click was interrupted by user input; state was reread before proceeding. An accessibility click lacked geometry; a fresh screenshot and coordinate click succeeded. No automated sign-in credential entry was needed. Optional-path rg probes encountered absent .github and .gitbook.yaml; no files were created there. Documentation-only changes require diff/navigation checks, not runtime tests.

## Filing recovery

Notion exact read-back, repository publication and newly filed record rendering are recorded in adjacent filing-receipt.json. Historical receipts remain unchanged. Public reader remains unpublished pending Michael's access decision; authenticated content verification supersedes the earlier inability to inspect the two recent records. No claim is made that archive links or all historical pages were verified.

