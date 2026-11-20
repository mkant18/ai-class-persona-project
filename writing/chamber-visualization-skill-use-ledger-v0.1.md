# Chamber visualization — skill-use ledger v0.1

2026-10-15 · America/New_York · Planning evidence for [proposed workplan v0.4](chamber-visualization-workplan-v0.4.md), not adoption or a runtime verdict.

## Inventory and consultation method

Enumerated `SKILL.md` files with `rg --files` in both requested roots: `C:/Users/micha/.codex/skills` (99 files) and `C:/Users/micha/.agents/skills` (42 files), 141 paths and 105 distinct directory names. Duplicate names were read once, generally from `.codex/skills`; duplicate installation does not imply byte identity. Full path inventory: [local inventory](../process/revision-2026-10-15-chamber-visualization-workplan-v0.4/local-skill-inventory-v0.1.json).

Used pinned UI Skills 0.2.4 via `node C:/Users/micha/.codex/tools/reel10/node_modules/ui-skills/bin/ui-skills.js`: `categories`, then `list --category` for accessibility, interaction, systems, visual, testing, motion, taste, craft, performance, typography and color. Captured 711 category memberships, 373 distinct registry entries before cross-root/local deduplication. [Registry inventory](../process/revision-2026-10-15-chamber-visualization-workplan-v0.4/registry-inventory-v0.1.json) records all inspected categories. Registry is a live catalog returned by the installed CLI, not a claim that every listed skill is installed or executed.

Loaded three additional registry skills through `get`: `kemiljk/interaction-contracts`, `kemiljk/semantic-html-first`, `jakubkrehel/better-typography`. Kept remote guidance subordinate to project/user instructions. No remote workflow, installation, image generation, app instrumentation or external upload was authorized by consulting a skill. No new browser-support or library-version claim needed web research.

Responsibilities: **E** = experience reviewer (game-like interaction/visual design); **P** = automation reviewer (phase/provenance/permissions); **A** = accessibility reviewer (responsive behavior/validation); **C** = coordinator (inventory, registry and final synthesis). Separate reviewers shared filesystem/context, were told not to revert others, and were planning agents, not isolated chamber personas. Exact reports are archived under [process review directory](../process/revision-2026-10-15-chamber-visualization-workplan-v0.4/).

“Consulted” means `SKILL.md` read with relevant sections/references as needed. It does not mean its whole workflow ran. All implementation, visual, accessibility, performance, security and Reticle verdicts remain **not run**. User's planning-only scope overrides instructions to build, install, generate assets, run broad audits, or require adoption gates.

## Consulted local skills → decisions

Each path below is relative to **`C:/Users/micha/.codex/skills/`**, except `ui-skills-root`, read at **`C:/Users/micha/.agents/skills/ui-skills-root/SKILL.md`**. Exact full paths and reference read scopes also appear in reviewer reports. Every row denotes the corresponding `<skill>/SKILL.md`.

| Skill | Owner | Workplan decision informed | Excluded or deferred prescription |
| --- | --- | --- | --- |
| ui-skills-root | C | Topic-first registry inventory; three targeted extra registry readings | User explicitly requested wider local consultation, overriding normal small-context preference; no implementation |
| chisle | C | Minimum useful adapter and fixed board; no speculative framework/graph engine | Never compress trust boundaries or requested acceptance detail |
| gpt-taste | E | Wide question/phase orientation; purposeful density and real fixture | RNG, AIDA, cinematic hero, stock imagery, packed bento, GSAP and marquees |
| impeccable | E, C | Operate/Read task hierarchy, complete states, bounded scope | Context launcher deliberately not run; coordinator used supplied context. PRODUCT.md/DESIGN.md absent. No craft-floor/UI edit, init, build or mandatory discovery interview |
| high-end-visual-design | E | Consistent layers and intentional mobile collapse | Luxury type, glass, double-bezel cards, giant spacing and mandatory animation |
| design-taste-frontend | E | Brief-first direction, loading/error/mobile coverage | Skill excludes dashboards/tables/multistep product UI; style/stack/promotional defaults not applied |
| emil-design-eng | E | Frequency gate; instant repeated actions; short interruptible optional drawer | Decorative springs, blur and animated evidence/votes |
| apple-design | E | Stable return, agency, immediate feedback, scalable type | Glass, gesture-only navigation, haptics and physical spring simulation |
| prototype | E | Compare three genuinely different views against identical task/data | No variant-picker build or implicit promotion/adoption |
| minimalist-ui | E | Flat document structure, restrained semantic color and readable leading | Compulsory bento/pastels, font bans, huge spacing and scroll reveals |
| animation-vocabulary | E | Distinguish manual replay, static highlighting and optional transition | Replay does not require animated scenes |
| animate | E | Purpose/frequency and cheapest-tool gate; CSS/native first | No animation construction or library addition |
| review-animations | E | Future checks for blocked input, repeated-use friction and focus | No motion approval without implemented interaction |
| find-animation-opportunities | E | Reject moving graph/votes; only optional occasional drawer seam | No invented current-app findings or file/line audit |
| improve-animations | E | Future shared motion tokens and deletion-first review | Code audit deferred; no app exists |
| create-design-md | P | Separate proposal from adopted visual evidence | No invented DESIGN.md/token standard before real design evidence |
| baseline-ui | P | Native primitives, local errors, useful empty states, tabular tallies | No forced Tailwind/Motion/cn or truncation of source text |
| improve-ui | P | Evidence-led, self-contained implementation slices | No rendered findings; user-selected versioned writing output supersedes its design-plans workflow |
| design-system-compliance | P | Later computed-style/token check after tokens exist | No compliance verdict now; token match is not accessibility proof |
| pick-ui-library | P | Inventory existing dependencies first; CSS for simple feedback | No curated library, virtualization or chart prerequisite |
| code-security | P | Validate imports, escape text, allowlisted IDs, server credentials | No client filesystem access or arbitrary active Markdown |
| llm-security | P | Least-privilege optional interpretation; untrusted output; human disposition | No model/broker authority or regex-only prompt-injection defense |
| test-error-states | P, A | Malformed export, stalls, 500, session loss and failed correction recovery | No network mocks or runtime coverage claim now |
| debug-broken-ui | P | Later click → request → durable state → rendered result evidence | Unobserved state is unknown, not unchanged |
| false-green-tests | P | Distinguish synthetic UI/mock success from actual integration | Never promote mock or unknown result to production pass |
| fixing-accessibility | A | Native semantics, names, focus return, linked errors, restrained announcements | No redundant ARIA or library migration |
| verify-keyboard-access | A | Focusability and action consequence plus independent native Tab test | Installed 3.6 synthetic Tab cannot prove native order or traps |
| mobile-native | A | Zoom/selectable evidence, capability-gated hover, real phone checks | No global selection/scroll suppression, PWA scope or forced native skin |
| break-ui | A | Long notes/IDs, empty/one/many, markup/Unicode, worst plausible data | No meaningless random stress or unsupported feature mandate |
| fixing-motion-performance | A | Brief optional opacity/transform; no continuous layout work | No scroll choreography, broad blur or permanent promoted layers |
| verify-ui-change | A | Declare observable consequence and corroborating evidence | No running-app verification during planning |
| install-and-verify | A | Tool installation is distinct from app connection/verdict | No all-agent installer, approval changes or @latest replacement |
| reticle | A | App-specific instrumentation/verdict required later | Daemon/tool presence is not a working app setup |
| replay-user-flows | A | A few critical asserted flows after real drive | Assertion-free clicks do not prove product behavior |
| agentic-tdd | A | Define fixture oracles and product consequences before implementation | App-emitted signals alone cannot prove persistence/security |
| audit-my-app | A | Later bounded control coverage and reconciliation | Broad crawl cannot substitute for role/phase tests |
| verify-form-validation | A | Correction errors, no invalid write, valid recovery, server checks | Do not duplicate native validation with unnecessary JS |
| verify-unattended | A | Compatibility-gated CLI fallback for later durable checks | No approval/config changes, installer, or claim without a saved verified flow |

Supporting references actually consulted: Impeccable `reference/shape.md` and `reference/operate.md`; break-ui `CATALOG.md`; code-security `rules/xss.md` and `rules/path-traversal.md` (first 80 lines each); llm-security `rules/prompt-injection.md` (100), `rules/output-handling.md` (80), `rules/excessive-agency.md` (55), `rules/misinformation.md` (65), `rules/sensitive-disclosure.md` (60). Numbers denote read-scope limits, not file lengths. No claim of complete security review follows.

## Additional registry readings → decisions

| Registry slug | Owner | Decision | Boundary |
| --- | --- | --- | --- |
| kemiljk/interaction-contracts | C | Explicit trigger/preconditions, pending/acknowledged state, interruption, recovery, persistence, stale responses and focus | Contract does not require a state-machine library; specification is not implementation authorization |
| kemiljk/semantic-html-first | C | Links navigate, buttons act, native forms/disclosures and table semantics; no custom graph keyboard scheme | Verify actual rendered controls later; no browser feature/support assertion from catalog text |
| jakubkrehel/better-typography | C | 60–75-character measure, unitless leading, rem sizes, selectable prose, wrapping IDs, complete text behind previews | Typeface/browsers remain choices; never rewrite exact source punctuation; no typography approval without rendering |

## Inventoried but not applied

| Matching installed candidates | Reason to defer |
| --- | --- |
| industrial-brutalist-ui, design-taste-frontend-v1, redesign-existing-projects | No adopted style or incumbent rendered UI; utility/readability portions already covered without importing a theme |
| image-to-code, imagegen-frontend-web, imagegen-frontend-mobile, brandkit, img2threejs | No raster, brand, mobile-app mockup or 3D deliverable; generated images do not solve exact text/provenance |
| stitch-design-taste | No Stitch artifact or native template to extract |
| arc, preline-mcp, preline-theme-generator, ask-sonner | No chosen component stack, theme or toast need; status remains inline and persistent |
| gsap-core, gsap-frameworks, gsap-performance, gsap-plugins, gsap-react, gsap-scrolltrigger, gsap-timeline, gsap-utils, animate-expo | No GSAP/native-app requirement; simple optional CSS state feedback suffices |
| fixing-metadata | SEO/sharing metadata waits for audience/publication decision |
| verify-login-logout, verify-optimistic-update, verify-pagination, verify-language-switch | Login/pagination/localization/optimistic behavior not chosen; auth boundary and honest save checks already specified. Installed 3.6 is not assumed compatible with 3.7 language workflow |
| verify-cli-run, false-green-tests duplicates, verify-* duplicates, install-and-verify duplicates | No tool build/install to verify; relevant unique skills read once |
| drive-desktop-app, playwright-cli, fix-what-i-pointed-at | No running native/web target or pointed-at defects |
| academic-research-suite | No new legal/persona research; inherited synthetic fixture only. Required when substantive coordinator research starts |
| Security testing, database, skill creation/installation and unrelated media skills in full local inventory | No matching implementation asset or authorized scan/install task |

Registry inventory includes additional style, platform, chart, 3D, animation and audit candidates. Only the three named extra registry skills were loaded beyond local readings; no registry package was installed. Breadth of consultation did not force a style, stack, library or service.

## Verification limits and ownership

Coordinator checked branch, inventory outputs, document links, required-topic coverage and diff whitespace/scope. Reviewers supplied design/contract/validation advice; coordinator wrote final workplan and this ledger. Exact review outputs are supporting evidence, not separate adoption decisions. Reticle 3.6.0 compatibility must be checked against actual advertised schemas/CLI before leases, mocks, clocks or replay examples are used; preserve state directory and telemetry settings. Actual keyboard and assistive-technology sessions are still required.

No app, model extractor, phase job, secure isolation boundary, permission service, visual prototype, native keyboard path, screen-reader path or export implementation was tested. Michael still owns audience/release, dashboard scope, supported platforms, actual interpretation service and prototype adoption. GitBook is excluded for this task; Notion filing/read-back is tracked in the separate process receipt rather than implied by local save.
