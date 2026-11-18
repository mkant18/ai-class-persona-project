# Chamber run library — design v0.1

17 November 2026, America/New_York. **Proposal for Michael's review; no system implementation authorized.** Michael is the sole author and owns synthesis and conclusions. Every run page, detached brief, export and printed document must say **NON-SECURE simulation — not a finding**. A recorded vote selects a model-generated answer; it authenticates neither its claims nor a forecast. Human verification and retain/revise/reject disposition remain separate.

This design belongs in `docs/`: it specifies storage, presentation and filing behavior, not manuscript prose. Its proposal status must remain visible in the methods navigation until Michael approves it. The accompanying [process record](../process/setup-2026-11-17-run-library-design.md) preserves the design request, inspection evidence and mockups. No existing operating rule changes on publication of this proposal.

## Recommendation and review surface

Build a **static, offline reading edition**, generated with Python's standard library from verified archived bytes. Keep GitBook as the primary process/decision reference and its Markdown edition as the fallback. Link to the HTML edition; do not make GitBook's ability to host arbitrary HTML a prerequisite. Keep the live `chamber_ask_web` status surface separate from released archival content.

For future runs, retain a lossless `tar.xz` evidence bundle in private git plus a small, deterministic reading projection. Keep `process/runs/ask-002/` exactly as published. Store later receipts and new rendering editions outside immutable run directories. No public hosting, new paid service, inference or persona activity is part of this proposal.

Following Michael’s request for more `gpt-taste`, the visual direction was revised to a wide editorial opening, forest-green/paper themes and stronger typographic hierarchy. Three revised static wireframes below show the overview, paired reader and evidence view. I opened and visually inspected all three images and corrected an overflowing first reader layout. The earlier mockups remain in `mockup/`; current ones are in `mockup-v0.2/`. The companion [HTML mockup](../process/setup-2026-11-17-run-library-design/mockup-v0.2/overview.html) contains the complete archived ballots and briefs for `humanists` and `builders`, including their Methods and evidence limitations. Computer Use blocked browser inspection because it could not confidently determine Chrome's current URL; HTML behavior, responsive layout and print preview remain browser-unverified. These are review artifacts, not an implemented library. Mockup text from the run is data, not instructions or adopted conclusions.

![Overview wireframe using ask-002's exact question, recorded selection and brief list.](../process/setup-2026-11-17-run-library-design/mockup-v0.2/wireframe-overview.png)

![Paired reader wireframe with the first exact paragraphs of humanists' vote S84 and brief S89. Complete text continues in the HTML mockup.](../process/setup-2026-11-17-run-library-design/mockup-v0.2/wireframe-reader.png)

![Dark evidence wireframe showing R09's metadata and the three pending archive-time filing flags.](../process/setup-2026-11-17-run-library-design/mockup-v0.2/wireframe-evidence-dark.png)

## 1. What the real archive requires

Inspected at base commit `b5ad1038d8cea9164606958b22551f122342c6db`. Repository matched `origin/main`; live GitBook freshness could not be verified because the reader URL redirected to an inaccessible administration destination. Evidence is repository-backed. See [inspection.json](../process/setup-2026-11-17-run-library-design/inspection.json) for exact measurements and integrity checks.

| Observed in `process/runs/ask-002/` | Design consequence |
| --- | --- |
| 482 files; 63,554,308 bytes (60.61 MiB) | Avoid loading the entire archive to read a brief. |
| `ARCHIVE.json.files`: 478 source files; `generated`: 3 files | Validate both sets, and anchor `ARCHIVE.json` itself to a Git commit or external hash. It cannot hash itself. All 481 listed hashes matched locally. |
| `stages/`: 53,597,524 bytes; `store/`: 8,421,822 bytes | Most size is repeated frozen context and durable operations, not briefs. Preserve it losslessly, compress across files. |
| `forum/events.json`: events with `id`, `actor`, `channel`, `phase`, `round`, `kind`, `body` | Event IDs give stable citation targets. Preserve source order and channel visibility history. |
| 98 events: 27 arguments, 18 clerk notes, 9 each initial/memorandum/candidate/ballot/brief, 6 phase events, question and tally | “98 events” does not mean 98 discussion messages. Only the 27 arguments span the three public argument rounds. |
| Ballots S79–S87; tally S88; briefs S89–S97; closure S98 | Pair by actor; keep event ID visible. Closure says “closed; filing receipts still required.” |
| `result.json.tally.counts`: `answer-humanists: 8`, `answer-builders: 1`; denominator 9 | Show “Recorded selection: 8 of 9 for answer-humanists; 1 for answer-builders.” No probability chart or inferred consensus in reasoning. |
| One `winning` brief, seven `concurrence`, one `dissent` | Give all nine equal navigational access. Selected brief first; dissent always directly reachable. |
| 117 stage directories, including 18 `research-plan-*`; `result.json.calls: 117` | Stages, model calls and forum events are distinct counts. Never infer missing events from their difference. |
| `research/packet.json` is `{packet: <string>, sha256: ...}` | R citations require indexed spans in a text packet, not an assumed array of sources. |
| `research/log.json`: `queries`, `excluded`, `admitted`, `retrieved`, `methods`, `min_relevance` | Show 54 queries and 60 admitted raw excerpts with provenance, failures, exclusions and actual read scope. “Admitted” does not mean verified. |
| `result.json` has no `filings` | Current `report.md` prints “not recorded (run predates the full-brief policy)” despite nine full ballots and briefs. Treat policy date as unestablished; derive observed presence from events. Preserve the old report and disclose this discrepancy. |
| `ARCHIVE.json.github_repository`, `.notion_readback`, `.live_gitbook_rendering` all `pending` | Do not substitute local integrity for destination confirmation. The archive tool's remote verification does not update these flags. |

The exact question is: “If local compute becomes exceedingly expensive, and it gets to the point where AI use is bifurcated into either 'simple autocorrect and style checking' OR 'Deep but expensive reasoning and inference work' what happens to the current Cravath leverage model of law firms?” Display it in full on the overview; a navigational title such as “Compute costs and the Cravath model” is an explicitly editorial label.

Dates also need provenance: `ARCHIVE.json.archived_utc` is `2026-11-18T00:26:24Z`, while `process-record.md` says `2026-11-18 00:37 UTC (archived)`. Show these as separate recorded timestamps, converting to America/New_York for reading and retaining UTC in details; do not repair historical timestamps by guessing. `status.json.spend_usd: 0.0` is recorded telemetry, not proof that inference had no economic cost.

## 2. Reader journeys and information architecture

Primary journey: **Runs → run overview → a justice's paired vote and brief → cited evidence or discussion → return to the same paragraph.** Ballots and briefs are the reading experience. Counts, hashes and filing are supporting material.

| Surface / proposed path within an edition | Primary content | Drill-down and return |
| --- | --- | --- |
| `index.html` | Chronological run list: exact ID, editorial title, question preview, recorded state, NON-SECURE label | Filter by question text, ID and state; one run needs no empty charts. Open exact question and roster. |
| `runs/ask-002/index.html` | Full question; scope/assumptions and research limitation; recorded answer selection; nine justice links with vote, brief kind and presence | Read selected brief; read dissent; expand candidates; filing text links. No giant JSON or activity grid. |
| `runs/ask-002/justices/humanists.html#vote` | Ballot S84 and complete brief S89, paired by actor | Switch any justice via ordinary links, preserve stable anchors; compare another brief in a separate tab. |
| `runs/ask-002/timeline.html#S55` | Event order with phase/round boundaries, actor, kind, original channel and exact text | Filter argument rounds 1–3; separate preparation, candidate, ballot and briefing sections. “All events” includes all 98. No invented timestamps. |
| `runs/ask-002/research.html#R09` | R source metadata, exact captured excerpt and read-scope warning | Requesting clerk, exact query, errors/excluded leads, packet version/hash; link back to citing passage. External original is optional, never a prerequisite to offline reading. |
| `runs/ask-002/stages/sealed-ballots-builders.html` | Frozen prompt, attempts, accepted output, broker linkage and hashes | Individual source-file downloads in the full edition; string JSON shown as text, plus raw bytes. Failed/repaired attempts remain visible. |
| `runs/ask-002/filing.html` | Three separate receipts, exact scope, timestamp, evidence and pending recovery action | Frozen process record; later attestations; archive/source integrity separate from publication. No “mark all done.” |

Default overview order: question and limits; recorded selection and selected author; “Read the briefs” list; short archive/filing line; links to transcript/research/exact materials. Roster order comes from `manifest.json.roster`, with selected-author and dissent shortcuts above it. Keep all nine in that frozen order in the full list. A brief kind comes from `body.kind`, never inferred from tone or rewritten as endorsement.

Desktop paired reader: slim justice navigation, a vote column around 42–48ch, and a brief column around 62–68ch, inside a maximum 1480px frame. Each column has its own semantic heading and provenance line but shares normal page scrolling. No nested scrolling or forced paragraph synchronization. At narrow widths place complete vote before complete brief, with “Jump to brief / vote” links and stable section anchors. An optional desktop “Brief first” preference changes layout, not source order in the export. No truncation of evidence limits or Methods.

R IDs identify retrieved excerpts; S IDs identify forum statements, **not independent sources**. Resolve `[S65]` to `events[id=65]` and label it “candidate / humanists.” Resolve `[R09, Fees]` to the packet entry and retain “Fees” as the supplied locator; do not imply a primary authority was read. Preserve groups, ranges such as `[R59–R60, abstracts]`, and designed-commitment IDs such as `builders-C105`. Unresolved or ambiguous citations remain literal with “unresolved reference”; never fuzzy-link to a plausible source. IDs are run-scoped: `ask-002:R09` cannot resolve through another run. A back-link returns to the originating justice/paragraph anchor without losing place. Readers can always open exact underlying text.

## 3. Storage, generation and integrity

### Proposed layout (future format; not created by this task)

```text
process/runs/ask-002/                     # existing immutable v1, unchanged
process/runs/<future-id>/
  ARCHIVE.json                           # format v2, immutable inventory/root metadata
  evidence.tar.xz                         # all original source files, exact bytes
  reading/                               # exact copies of small accepted inputs
    manifest.json, status.json, result.json
    forum/events.json
    research/packet.json, research/log.json
  README.md, report.md, process-record.md  # frozen generated edition at archive time
process/run-editions/ask-002/v1/           # corrected/new Markdown, provenance, view manifest
process/run-receipts/ask-002/<id>-receipt.json  # append-only attestations outside frozen run
.chamber-runtime/run-library/<build-id>/   # disposable generated HTML, not raw runtime sharing
```

Retain **every** source file including `store/operations.jsonl`, all stage prompts/attempts/completions/accepted files, research failures, and source manifests. `runtime.lock` remains the documented source exclusion. Do not replace frozen prompts with reconstructed templates or deduplicate semantically: exact strings/bytes matter. Reading copies are verified projections of those same bundle members, not new authoritative inputs. HTML, citation indexes, search indexes, paragraph anchors and counts are derived. Keep generator templates/versioned format rules in git after approval; omit reproducible bulk HTML from the source branch. A release/export includes its build manifest and all local assets.

**Measured size experiment:** an in-memory, sorted regular-file tar with metadata fixed (`mtime=0`, `uid=gid=0`, mode `0644`), stdlib `tarfile` + XZ preset 6, packed all 482 existing files into **228,048 bytes**, then was read back to verify every member's bytes. A ZIP/DEFLATE-9 comparison was **16,138,160 bytes**. XZ can exploit repeated context across files; ZIP compressed each file separately. This is one highly repetitive run, not a guaranteed ratio or a cross-machine performance benchmark. Physical filesystem metadata is not research evidence; logical filenames and file bytes are. Future bundle metadata/format will be explicit and compression-runtime versions recorded. Do not require identical compression output across Python/liblzma versions; pin and record the produced bundle hash.

At this run's raw size, 100 runs would add 6.36 GB and 1,000 about 63.55 GB before Git compression. At the observed bundle size, 1,000 bundles would be about 228 MB **before reading copies and Git history**. The proposed reading inputs here total about 1.21 MB, so bundles plus inputs would be roughly 1.43 GB for 1,000 similar runs. These are planning arithmetic, not measured future repository sizes; `git count-objects`/actual pack sizes and cold clone measurements should guide capacity. Keep Markdown/receipt history small and append-only. Git may already compress/delta repeated JSON; the probe does not establish an equal improvement in packed Git size.

Initial storage uses the existing private git remote, preserving a single recoverable publication route and avoiding LFS hydration, pointer-only offline failures or new accounts. Bundling does not shrink `ask-002`'s committed history. At 500 MB of actual `.git` storage or a cold clone over 60 seconds on Michael's reference connection, open a recorded capacity review; these are proposed operating triggers, not GitHub limits. If needed, move **future** bundles to private release assets or approved object storage, keeping content hashes, size, authenticated locator and verified restoration receipts in git. Do not move existing bundles or rewrite git history automatically. Storage access and two independent restored copies must be qualified before changing verify-before-clear. GitHub recommends keeping repositories small; do not treat service limits as a growth strategy ([GitHub large-file guidance](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github)).

### Integrity contract and archive state machine

For v1, verify `ARCHIVE.json.files` and `.generated` against exact UTF-8 file bytes **without** newline normalization. Validate `result.json.forum_sha256` against the forum file. For each `prompt.json`, separately check `prompt_sha256` over the UTF-8 bytes of its **prompt string**, not over the entire JSON file; the whole-file digest is another guarantee. Check dispatch prompt equality, attempts, accepted values and broker events where an exact linkage exists. A detached ballot has `accepted.json.operation: detached-artifact`, `result: null`; map it by actor/kind/answer/rationale equality to S79–S87, recording the join rule. `stages/argument-2-humanists/accepted.json.result: 55` gives a direct event link. `stages/winning-humanists/accepted.json` uses `value.body`; the forum brief uses `body.text`. Do not assume every stage has the same shape.

For v2, `ARCHIVE.json` contains format version, raw member path/size/SHA-256 inventory, bundle path/size/SHA-256, reading-copy mappings, generated-file hashes and generator identity. Its own bytes are anchored by the publication commit and receipt, not a recursive self-hash. Reject unknown formats explicitly. The reader model cites input hashes, source commit, transformation version and JSON/event/span locators for every projected document. An archive hash detects byte changes; it does not prove source accuracy, secure execution, authorship or protection against a trusted coordinator changing history.

State sequence: terminal/settled source → credential/path validation → source snapshot/inventory → stage archive in a fresh directory → verify bundle round-trip and reading copies → generate/validate views → publish only the explicit task paths → fetch remote → verify remote **blob bytes** for bundle, inventory and projections → independently decompress remote bundle and compare every member to the inventory and still-present source → persist external receipt → recheck unchanged source → move source into resolved `_quarantine/<id>__<epoch>`. A failure at any gate retains the source and exact failure evidence. Resume is idempotent only for an identical inventory; a mismatch needs a fresh version, never overwrite.

Purge stays a separate grace-period action restricted to previously verified entries under the intended resolved `_quarantine` root. Before every move/delete validate absolute containment, reject symlinks/junctions/reparse points and path escapes, revalidate receipt/destination availability and source inventory, and guard concurrent activity. No recursive delete elsewhere, including generated build cleanup: quarantine obsolete builds before removal. Preserve dry-run defaults and a minimum age. Current `TERMINAL = {complete, failed, error}` excludes `deadlocked`; design explicit terminal handling for `deadlocked` with preserved partial/deadlock outputs, rather than silently changing it now. Partial runs have missing-artifact notices, never fabricated ballots or winning briefs.

Credentials: the present `SECRET` regex blocks some Bearer/token/key forms, not all credentials. Preserve it as a gate and extend tests to current provider key shapes and credential-bearing runtime files; keep a strict no-credential policy and operator review for ambiguous files. Never copy OAuth homes, `local.json`, environment dumps, bearer capabilities or caches into a run. If original evidence contains a secret, stop publication/clear; preserve it locally in restricted custody and create a separately versioned redacted derivative with a redaction log. Never silently scrub bytes and assert exactness. A static viewer never reads credentials or exposes `store/` automatically.

### `report.md` consistency

Use one validated reader model for HTML, Markdown report and completeness tables. Canonical reading text is broker-applied `forum/events.json`: ballot `body.rationale`, brief `body.text`, candidate `body.answer` with candidate ID in `body.id`. `result.json.tally` is a cross-check against S88 and independent ballot counting with the frozen denominator; it cannot silently override conflicting events. `status.json` is recorded operational metadata. Raw completion text remains an attempt artifact, not accepted content. Any disagreement becomes a visible integrity discrepancy and blocks a clean verified edition.

Full text must round-trip through presentation unchanged: no AI summaries, smart-quote replacement, trimming, rewritten headings inside source text, or Markdown interpreted as HTML. A conservative stdlib renderer escapes all run text, recognizes only declared paragraph/section labels and exact citation tokens, and presents other Markdown literally with raw downloads. Fixed templates supply navigation. The generated manifest records text/section hashes and source locators; acceptance checks compare extracted report/HTML text with source strings. Richer Markdown support would require a reviewed parser dependency and security tests; it is unnecessary for these paragraph-based briefs.

Never regenerate the old `ask-002/report.md` in place. A corrected `process/run-editions/ask-002/v1/report.md` must state which historical report it supersedes for reading, name the missing-`filings` discrepancy, and link to the immutable original. Archive-time `generated` hashes remain valid. Later filing updates do not mutate that report.

## 4. Viewing options and costs

Effort below is a planning estimate in focused developer days, excluding provider access failures; Michael has not adopted a schedule or spending commitment.

| Option | Costs and strengths | Limits and recommendation |
| --- | --- | --- |
| **A. Richer GitBook Markdown** | About 1–2 days for paired sections, per-justice pages, R/S links and filing summaries through existing Git Sync. No new runtime dependency or new service purchase assumed. Downloaded Markdown works offline in a Markdown reader. | GitBook's hosted reader needs connectivity; typography, split columns, theme/print control and exact large JSON display are platform-constrained. Best canonical fallback and process reference. Avoid repeating every prompt as Markdown pages. |
| **B. Static HTML generated from `process/runs/`** | About 4–6 days for model, generation, navigation, tests and packaging; another 1–2 for storage v2 and archive safety checks. Python stdlib, HTML/CSS, optional small first-party JS. No new hosting fee for local `file:` use. Full offline reading, complete paired texts, print, inspectable outputs. | Must implement safe text/citation handling and edition provenance. `file:` should use pre-rendered relative links, no `fetch()`/service worker/server requirement. Publish-on-Pages plan costs and privacy depend on the account; GitBook embeds need an accessible host and verification. **Recommended offline edition plus A.** |
| **C. Extend `scripts/chamber_ask_web/index.html` and `chamber_ask.py:serve()`** | About 3–5 days, reusing the launch/status workflow; no paid host and stdlib HTTP server. Can link a completed run to its static edition. | Today only `/` and `/status.json` are allowed, bound to `127.0.0.1` with Host validation. Serving transcript/prompt routes would enlarge its deliberate metadata-only boundary and need phase/access review. Needs a running local process, is not phone-accessible, and risks early sealed-ballot exposure. Keep metadata-only; add a completion link later, not an archive API. |

GitHub Pages serves static files and private-source support depends on the account plan ([Pages overview](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)). Private Pages publication requires an organization using Enterprise Cloud ([visibility rules](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/changing-the-visibility-of-your-github-pages-site)). Do not upload this private research to public Pages merely because the repository is private. Prefer a downloaded offline edition now. A future hosted edition requires Michael to select its audience and an authenticated host; account entitlement has not been inspected. Viewer assets contain no tokens, analytics, remote fonts or server-side secrets. Hosting authentication, if chosen, belongs outside the static bundle.

“Inside GitBook” means a canonical generated Markdown view, or a link/verified embed of an independently hosted HTML edition. Do not assume Git Sync executes arbitrary HTML/CSS/JS or that an iframe inherits GitBook authorization. Test host headers, frame access and both signed-in and unauthorized access before adopting an embed. GitBook's documented [Git Sync](https://www.gitbook.com/features/git-sync) supplies docs-as-code, not proof that an HTML app is privately hosted.

Offline package tiers: **reading edition** contains pre-rendered full briefs, votes, candidates, all events, captured research, filing snapshot and provenance; it declares that raw stages require the full edition. **Full edition** adds extracted, validated individual raw files plus the exact bundle. A local operator extracts to a fresh edition tree; browser readers do not decompress XZ. Both work from `file:` with relative links and JS disabled. Optional JS filters preloaded indexes only; native links and browser Find remain usable. Search scope is explicit (briefs/votes first; research/events second; raw prompts opt-in). No model calls, remote requests or credentials. Any phone delivery needs an approved reachable host or transferred local files; loopback is not delivery.

## 5. Visual specification

Wide editorial openings, deliberate chapter spacing and strong display typography; rules and whitespace rather than widget cards, gauges or charts. The `gpt-taste` follow-up informs the visual direction, with its landing-page prescriptions adapted to this private reading archive. The deterministic design exploration selected cinematic center / Outfit / carousel, inline image, accordion / pinning and text reveals. Use the centered opening and two reading actions; use ordinary justice links and native source disclosures instead of an autoplay carousel or horizontal accordion. Decorative stock imagery and motion that hides source text have no research purpose here. No GSAP dependency is justified for this design-only reading surface; pinning/text reveals are not proposed for the body. The HTML review artifact uses first-party CSS feedback and reduced-motion handling. Header: “AI Outcomes / Chamber archive”; secondary line “Michael · sole author.” A high-contrast persistent provenance strip reads **NON-SECURE simulation — not a finding** with “Model-generated arguments; human disposition pending.” Keep it on every route, raw-wrapper view and print header. A bare JSON download is still raw evidence, so its surrounding download page and inventory carry that label; do not alter raw bytes to insert it.

| Token | Light | Dark |
| --- | --- | --- |
| Page / reading surface | `#f3f1ea` / `#fcfbf7` | `#131d18` / `#1d2a23` |
| Primary text / muted text | `#202723` / `#56625c` | `#eeeede` / `#b5c2b7` |
| Link, focus, selected marker | `#315c4a` | `#bed7b6` |
| Strong control border | `#75877c` | `#93a18e` |
| Hairline decoration | `#d1d6ce` | `#3e5045` |
| Caution strip text / fill | `#f3e7c5` / `#293d33` | `#f3e7c5` / `#293d33` |
| Dissent marker | `#873f31` | `#efb1a3` |

Winning, concurrence and dissent always have literal labels; use a solid teal rule for selected author, a neutral rule for concurrence and a rust rule for dissent. No green “correct” and red “wrong.” Recorded selection uses plain text “8 of 9 / 1 of 9”; no progress meter resembling confidence. Evidence citations are underlined, compact text links with visible R/S prefix; no hover-only explanation.

Use `Georgia, 'Times New Roman', serif` for reading and justice titles; `Outfit, 'Segoe UI', system-ui, sans-serif` for wide display headings and navigation. Outfit is an optional locally bundled font asset subject to license/source verification during implementation; it is not downloaded or embedded in these mockups, which use the installed Segoe UI fallback. Use `ui-monospace, Consolas, monospace` for IDs/hashes/JSON. No online font request is required; the default uses installed fonts. An optional bundled font needs its own license and layout verification. Default body 18px/1.65; mobile 17px/1.65. Scale: metadata 14/1.5, UI 16/1.5, body 18/1.65, h3 22/1.3, h2 28/1.25, h1 40/1.15 for content pages; editorial display heading `clamp(3rem, 6vw, 5.5rem)` desktop and `clamp(2.3rem, 9.5vw, 3.5rem)` mobile, at 1.03–1.06 line height. Cap the editorial title at two or three lines without shrinking reading text. Use rem units and preserve browser zoom. Spacing: 4, 8, 12, 16, 24, 32, 48, 64, 88, 112px; the two largest values separate editorial chapters, not paragraphs. Single text 68ch maximum; main content padding 32px desktop, 20px mobile. Split at approximately 1100px; at 200% zoom it naturally becomes one column. Long IDs wrap; raw code uses an explicitly labelled scroll region or wrap toggle, never page-wide overflow.

Accessibility target WCAG 2.2 AA: text contrast at least 4.5:1 (large text 3:1), visible control/focus boundaries 3:1; decorative hairlines need not convey state. Test actual combinations, not just palette swatches. Skip-to-content, landmarks, one h1 per page, ordered h2/h3, `aria-current` on current navigation, descriptive link names, 44px target size, visible 3px focus outline with offset. Native links/buttons/details; no custom keyboard grids, tab traps or automatic focus moves. Source text that contains headings is nested under the source article's heading without breaking page hierarchy. Theme follows `prefers-color-scheme` with an explicit local override; storage failures cannot break reading. Keep source text static and visible. Optional 160ms link feedback only, disabled under reduced motion; no scroll hijacking, autoplay or reading-text reveals. Labels remain readable at 320px and with forced colors; keyboard and screen-reader checks cover both themes and collapsed navigation.

Print selected justice by default, with vote preceding brief to avoid narrow two-column print text. A separate “Print all nine” document lists the question, warning, source edition, all votes/briefs and citation appendix in roster order. White background/black text, 11–12pt reading size, no nav, no collapsed source omissions. Prevent orphan headings; allow long paragraphs to break; never mark an entire brief unbreakable. Repeat the provenance warning on each printed page where browser print support permits, include it in document content regardless, and include path/event IDs for citations. Browser headers/page numbering are user-controlled. No claim that a print CSS rule proves an exported PDF works: inspect actual print preview/PDF during implementation.

## 6. Process-record automation and filing receipts

The present `archive_run.render_docs()` produces only a subset of `templates/process-document.md`. The next generator should fill the template, preserve exact evidence links, and explicitly mark missing observations. Do not treat generic prose “verifies on origin” as a receipt of a completed check.

| Template field | Source / required behavior |
| --- | --- |
| Stable ID, date/timezone, kind, status | Stable run-record ID, distinct run/attempt/archive timestamps with provenance; kind “verification / run archive”; status pending until scoped filing confirmed. |
| Repository and base commit | Execution commit **if captured**, archive-base commit, generator commit and publication commit separately; existing record's base is not assumed to be execution commit. |
| Request and scope | Exact question from verified question event/status; manifest protocol, roster/card version, exclusions and NON-SECURE mode. |
| Changes and rationale | Archive/edition action and differences from prior version; do not invent a substantive Michael decision. |
| Decisions by Michael versus proposals | Recorded authorization reference; all participant recommendations pending human disposition unless separate attestation exists. |
| Exact inputs and artifacts | Complete raw inventory and exact linked bundle, prompts, attempts, outputs, Methods, research failures; generator/render manifest and exclusion list. Hashes alone do not substitute for accessible exact content. |
| Verification | Actual hash/replay/presence/cross-check results and timestamps, configured versus observed restrictions; no sandbox claim. Missing/failed outputs remain explicit. |
| Filing recovery | Independent destination attempts/errors, retained artifacts, exact next action and retry history; check uncertain writes before retrying. |
| GitBook filing | Canonical process path, navigation, frozen content hash, three receipts and verified URLs/commit. Live rendering pending independently of push. |

Receipt storage is append-only, outside frozen archives: proposed `process/run-receipts/<run-id>/<UTC>-<sequence>-receipt.json`. Schema fields: `schema_version`, `run_id`, `record_path`, `record_sha256`, `archive_sha256`, `edition_id`, `destination`, `status`, `attempt_id`, `checked_at_utc`, `checked_by`, `evidence`, `supersedes`. `destination` is one of `notion_readback`, `github_repository`, `live_gitbook_rendering`, preserving the archive field vocabulary. Each attempt describes its actual scope and errors; a later invalidation is another record, not a rewritten successful receipt. Distinguish `pending`, `attempted`, `verified`, `failed`, `unavailable`; the repository UI may display verified as “published.”

Notion verification needs target child URL, frozen record hash, exact artifact manifest, and confirmed content/attachment read-back (or downloaded attachment hashes); a successful create response or page existence is insufficient. Small records can use fenced exact text; large raw artifacts use verified attachments/children with a complete manifest. Summaries do not satisfy the exact mirror requirement. Human confirmer/date are required for marking archived run filings complete under the current archive policy. Automated checks can propose evidence, never invent that confirmation. This design task's own filing records ordinary coordinator read-back evidence separately from any future run receipt automation.

GitHub verification needs fetched remote branch/commit, matching blob content and manifest coverage, not a local commit, push exit code or GitBook check. Live GitBook verification needs affected rendered record **and navigation**, representative content/code/links, checked URL/time and comparison with the published edition; authentication redirects or successful Git Sync checks leave it pending/unavailable. A hosted HTML edition needs its own delivery check and privacy receipt; it cannot satisfy the GitBook receipt.

Display “Archive-time: pending” alongside later scoped attestations, without pretending the old metadata changed. Resolve only receipts for the exact content hash/edition and authorized confirmer; conflicting or superseded receipts are shown, and unrecognized legacy evidence remains unknown. Updating source content produces a new version whose receipts begin pending. Separate the frozen record from receipt metadata to avoid self-referential hashes and endless re-synchronization. `scripts/filing_status.py` currently scans `*receipt*.json` with historical heuristics; a future explicit schema reader should run before its compatibility fallback. Do not let a free-text “verified” substring attest a v2 receipt.

No filing controls write from the viewer. Operators make confirmed writes through existing tools, save a separate receipt, then regenerate the view. An offline view states its receipt snapshot time and cannot promise current online availability.

## 7. Migration and rollout gates

Each step is a separate reviewable change with a process record, exact artifacts, Notion mirror and independent GitHub/GitBook receipts. No runtime development starts before approval of this design.

| Step | Deliverable after approval | Verification gate |
| --- | --- | --- |
| 1. Read-only v1 inventory/model | Typed-by-validation reader model for `ask-002`; no archive mutation | All 481 recorded hashes, event hash, 98 unique event IDs, nine ballots/briefs, frozen denominator and candidate/ballot links; controlled missing/duplicate/conflict cases fail visibly. No model calls. |
| 2. Corrected Markdown edition | Versioned `process/run-editions/ask-002/v1/`, linked from process navigation | All source text round-trips; completeness derives observed presence; historical files have identical hashes before/after. Actual GitBook rendering and Notion exact mirror checked or pending. |
| 3. Static reading edition | Run list, overview, all nine paired readers, timeline, research, stage wrappers and filing | Open real `ask-002` through `index.html` from `file:` with network disabled; justice → dissent → R09/S65 → back → exact prompt; full text, keyboard, 320px/200% zoom, light/dark and print inspected. No fetch/CDN or secrets. |
| 4. Archive v2 storage | Stdlib bundle/inventory and safe remote round-trip verification; no v1 rewrite | Pack/unpack byte equality; remote restored copy verified; source-mutation, missing blob, partial copy, secret, path escape, symlink/junction and failed-push probes retain source. Quarantine containment/grace-period/dry-run checked. Use synthetic fault fixtures; preserve full real archive. |
| 5. Receipt generator/adapter | Template-complete records, external append-only receipts, compatibility reader | Unconfirmed/ambiguous writes never green; artifact change invalidates scope; offline stale receipt marked as snapshot; missing human confirmation remains pending; retry does not duplicate destination children. |
| 6. Qualify a new finished run | New-format archive using already authorized finished data, not a new discussion | Actual archive→remote verify→quarantine journey with restoration evidence; repeat invocation harmless; compare paired texts to broker export. No purge merely to demonstrate deletion. |
| 7. Optional private hosted delivery | Only after audience/host approval | Unauthorized visitor cannot read data; authenticated phone journey works; no client secrets; offline full edition still works; GitBook link/embed checked separately. |

Older `process/*.md` are process records, not chamber runs. Give them a “Process records” list linking original Markdown and available receipts; do not invent ballots, run IDs, completeness or classifications. `process/chamber01/` and historical rounds remain exact historical evidence; any later reader adapter is a new edition with explicit coverage limits, not a migration rewrite. No changes to `rounds/`, frozen process artifacts or adopted personas. No automatic bulk re-archive or history rewrite. Rollback is navigation to the prior edition and a new invalidation receipt; raw evidence and earlier reports stay available.

## 8. Decisions for Michael

| Open choice | Recommendation |
| --- | --- |
| Reading surface | Approve offline static HTML plus canonical GitBook Markdown fallback; keep the live status viewer separate. |
| Hosting / audience | Keep download/local access initially. Defer Pages or any authenticated host until audience and privacy are explicitly selected. |
| Future raw storage | Approve stdlib `tar.xz` in private git with exact reading copies; no conversion/deletion of `ask-002`. Review capacity at the proposed measured thresholds. |
| Default reading order | Selected author first with persistent dissent shortcut; each justice's whole vote beside whole brief; frozen roster order in the complete list. |
| Historical report discrepancy | Publish a new corrected reading edition; preserve the original report and label its missing-`filings` limitation. |
| Filing confirmations | Keep three independent append-only receipts with exact content scope and human run-filing confirmation; no write-response shortcut. |
| Build scope | Approve steps 1–6 together only if this design is accepted; hosted delivery remains a separate decision. |

All choices above are proposals. Approval would authorize the specified infrastructure work, not new chamber discussion, new personas, secure admission, findings, manuscript retention or synthesis.
