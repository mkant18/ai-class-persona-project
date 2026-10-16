# verification-2026-10-15-pstack-ponytail — pstack installation and repository audit

Date and timezone: 2026-10-15 through 2026-10-16, America/New_York.
Kind: setup / verification.
Status: audit complete; destination receipts tracked separately.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Repository and base commit: mkant18/ai-class-persona-project, 8c6ae795709e69b10a25fe369e80a97b91bbccfc.

## Request and scope

Exact first request:

> Please run the pstack and ponytail skills on this repo with several subagents

Exact follow-up:

> Can you find pstack repo online, install it, and then run it and ponytail through sub agents?

Read-only repository audit plus user-level skill installation. No source fixes, new research participants, persona changes, live chamber runs, model generation, credentials, Docker operations or external messages. One local operator and bounded chamber concurrency assumed. Michael remains sole author. Existing untracked work preserved, including files appearing while this audit ran.

## Installation and inspection

Source: https://github.com/backnotprop/pstack, standalone mirror of Cursor pstack. Pinned commit: 6f131f137de64fdaf928278c0fd9ecec520ccbee, plugin version 0.15.25. Installed all 54 skill directories, 133 files, into C:/Users/micha/.codex/skills through the bundled official skill-installer Python helper, using --repo backnotprop/pstack --ref 6f131f137de64fdaf928278c0fd9ecec520ccbee and every skills/<name> path. No target scripts, setup hooks or dependency bootstrap executed. Skill discovery is available next turn; installed files were explicitly read during this task.

Current static scan: pinned SkillSpector 2.12.0, --no-llm --format json. Exit 1 produced a complete report. Aggregate score 100/100, CRITICAL posture, maximum individual severity HIGH; 24 findings. Semantic reviewer returned CAUTION. This is a documented-risk installation, not a clean scanner verdict or runtime safety certification.

Coordinator inspected all ten HIGH findings. MP3 on feature-map links and append-only logging describes navigation/recordkeeping; AS1 locates a project verification skill; reflect RA1 findings describe explicitly read-only, transcript-scoped MCP lookups with injection warnings. These are explained workflow instructions. SC2/TM2 identify the real remote privileged Tailscale installer in make-bot-ui. TM1 identifies documented force-with-lease and reset-hard instructions in shipping/worktree playbooks. Those are high-authority optional workflows, unnecessary here and not executed. Medium findings include broad autonomy, persistent setup/model files and cross-skill references. Higher-priority message authorization, file-preservation rules and repository scope override those instructions. No unexplained hidden behavior was found in targeted semantic review. Avoiding helper execution bounds this run; installing files does not make future use automatically safe.

All installed files match the pinned checkout after CRLF/LF normalization. Initial byte comparison failed because Git checkout converted newlines; normalized comparison passed for all 133 files. Exact installed UTF-8 contents and original installed hashes are preserved in five installed-skills-*.json archives, with upstream license separately preserved.

## Audit execution

Applied pstack swarm partition-and-aggregate workflow and interrogate review rubric/lead judgment, alongside ponytail full and ponytail-audit. Three audit reviewers covered runtime, gateway/isolation boundaries, and cross-cutting client/tests/current documentation. Separate fourth agent reviewed pstack before installation. Stages were Frame, Fan out, Aggregate, Report; all completed.

All reviewers used inherited current model and history. Cursor's default Claude/Grok models are unavailable in this runtime; this is same-model shared-workspace coverage, not a multi-model adversarial panel or secure persona run. Workers were instructed read-only but inherit host tools. No sandbox enforcement claim. No agents were research participants.

Exact audit assignments were frozen before dispatch. Exact invocation wrappers and inspector assignment are archived in dispatches.json; inspector prompt was only saved retrospectively, a filing-order deviation. No persona packet was created. Exact final outputs appear in the linked archive. Agent intermediate observations are summaries, not independent verification.

## Lead findings

What this repo does: stores legal-futures research and runs staged chamber simulations with durable records. Expected load is one local operator with bounded concurrency.

### Must fix

1. **Null submission kind bypasses phase admission** — scripts/chamber_forum.py:71–73. During ballot or another phase without an expected post kind, JSON null matches the missing expected kind and admits an own-channel post. Runtime reviewer reproduced event acceptance. Require an explicit expected kind before equality, and test ballot/closed null submissions. No cross-chamber disclosure demonstrated.

2. **Valid packets can pass supervisor and fail worker size validation** — scripts/chamber_isolation.py:61 and runtime/chamber-worker/worker.py:100. A packet with 100,000 one-character list entries is 400,007 bytes in supervisor compact JSON but 500,007 bytes in worker default JSON. Security reviewer reproduced rejection with real functions and mocked syscall/frame input. Use the same compact encoding for both checks; test near-boundary acceptance and oversized denial. Container/provider execution was not performed.

3. **Accumulated valid transcripts exceed client response limit** — scripts/chamber_worker.py:18–20 and scripts/chamber_runtime.py:305. Six permitted 190,000-character research requests produce a valid response larger than the client's 1,000,001-byte read. Cross-cutting reviewer reproduced a socket-client failure against a temporary broker. Define an explicit shared response contract; if full transcripts beyond the bound are supported, retrieve bounded chunks. A larger arbitrary client constant alone leaves the mismatch.

### Should fix

4. **Malformed ballot values bypass schema retry handling** — scripts/chamber_launch.py:85 and :170–177. An array/object answer raises unhashable TypeError during set membership instead of schema ValueError, skipping the normal rejected-output receipt/retry route. Runtime reviewer reproduced the exception. Validate ballot field types before membership and test retry handling.

5. **Current entry-point status contradicts adopted case intake** — README.md:17, docs/chambers.md:11/17/27, docs/README.md:21 and docs/chamber-operator.md:3. Those current statements still defer the first task while docs/README.md:19 and the chamber01 preparation record document supplied 2027 hiring question and authorized non-secure simulation. Update current statements to the preparation record; retain writer/exposure, secure-admission and human-verification limits. Preserve historical records.

No justified deletion or dependency-removal finding. No source fixes applied because both review skills call for a report without automatic changes. Lead accepted five concrete findings, rejected no supplied findings, and treated known secure-admission limits as documented constraints. Review slices had different ownership; absence of duplicated findings is not evidence of independent cross-model agreement.

Verdict: repair null-kind phase admission first, then reconcile packet/client bounds and ballot validation.

## Verification and limits

Coordinator ran five local test modules through unittest discovery: test_chamber_forum.py, test_chamber_gateway.py, test_chamber_launch.py, test_chamber_runtime.py, test_chamber_security_review.py. All 48 tests passed in 3.713 seconds. Exact command is archived in verification.txt; summary excerpt retained, full verbose terminal stream not separately frozen. Existing tests do not cover the reproduced defects.

Reviewers separately reported 40, 27 and 26 passing overlapping tests. These counts are not additive. Reproductions and reviewer checks are recorded verbatim in outputs. Coordinator inspected implicated source regions and current metadata, and verified installation contents. No independent rerun of each worker's reproduction; those remain clearly attributed worker evidence.

Not checked: Docker integration test module, live providers, credentials, actual syscall denial, real chambers, UI behavior, complete historical research corpus, unrelated untracked work. Green mocked/software tests do not admit secure runs.

## Exact inputs and artifacts

[Archive manifest](verification-2026-10-15-pstack-ponytail/manifest.json) lists each archived file and SHA-256. [Archive index](verification-2026-10-15-pstack-ponytail/README.md) links exact dispatches, assignment prompts, final reports, applied ponytail instructions, scanner output, verification notes and five full installed-source archives. The five JSON parts preserve full installed file content, not hashes alone. The pinned source and license identify provenance.

## Filing recovery

Notion read-back, GitBook repository publication and live rendered verification are tracked independently in verification-2026-10-15-pstack-ponytail-receipt.json. Frozen record content is not recursively archived inside itself. Repository publication uses existing origin/main Git Sync, with only this task's files staged. Live GitBook fetch attempts returned inaccessible/internal-error results through web tooling; no rendered freshness claim.

