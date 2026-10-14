# Exact changed artifacts v0.1

Date: 2026-10-14, America/New_York. Contents frozen before filing; receipt stored separately.

## AGENTS.md

SHA-256: 6F54B947229FBD51390AAE869F05801A9ADD2749C840AC45F80E03EB8C3A48E3

````text
# AI class persona project

Michael owns synthesis and conclusions. Personas are placeholders until replaced by Michael.

For this repository only, GitBook is the primary reference for project process, requirements, decisions and other metadata. Before coordinator work, follow docs/gitbook-metadata.md: fetch origin/main, safely integrate incoming changes, and read the current GitBook-backed workflow and relevant process records. Publish completed changes and exact records through the existing Git Sync route after each task and before freezing dependent work. Recheck freshness before dispatch. Notion remains a required archival mirror. Keep repository publication and live GitBook rendering verification separate; disclose stale or unavailable sources. These requirements apply to coordinators and tool-using project agents, never to blind drafting personas.

For creation or revision of any persona follow docs/persona-design.md, docs/persona-research.md and prompts/persona-intake.md. Support named speakers, composites and original perspectives. Revisions start from the exact baseline, capture requested changes and protected commitments, and return a versioned diff with targeted calibration. Accept articles, books and interviews with provenance and read-scope limits. Use academic-research-suite in coordinator research preparation; blind drafting personas remain no-tools and cite the frozen packet. Distinguish documented speaker positions, designed commitments, inferred extensions and independent academic evidence. Never fabricate speaker statements, interview answers or endorsements. Michael adopts new or revised cards explicitly; preserve baseline versions and historical rounds. Archive copyrighted sources only within permitted scope; record short supporting excerpts, locators and access limits instead of reproducing entire books without permission.

For a discussion request, act as coordinator: freeze topic, assignment, source packet, and persona versions; spawn one fresh child per persona with no inherited transcript (fork_turns="none" where available). Explicitly provide shared rules and exactly one persona card. Never forward drafts or verdicts during the blind round. Batch when concurrency is limited. Collect outputs centrally after all drafts finish.

Use only the supplied assignment and evidence packet. No tools, browsing, files, memories, delegation, or messages to other agents. Do not inspect other drafts. Cite supplied source IDs; unsupported claims must say "not in source". Distinguish hypothetical assumptions from facts. Return an independent draft, not Michael's conclusion. Include Position, Mechanism, Strongest objection, Evidence limits, and Methods.

The coordinator may use tools to prepare packets and save results. The no-tools rule applies to drafting personas. If source texts are too large, stop and design a restricted retrieval route before claiming isolation.

Record every created artifact, prompt, output, change, and verification in both the Notion process page https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48 (or its children) and the GitBook Process records space through versioned Markdown in process/ and the existing repository Git Sync. Preserve exact contents, versions, and limitations. Track Notion sync, GitBook repository publication, and live GitBook verification separately. Process filing is complete only after Notion read-back and GitBook repository publication are confirmed; unavailable destinations remain pending. Never claim live GitBook synchronization without checking the rendered destination.

Follow docs/notion-process.md for filing and recovery. Use templates/process-document.md for setup, revisions, verification, and decisions; templates/round.md for discussion rounds; prompts/persona-dispatch.md for each fresh persona. Include the filing handoff instructions in every dispatch, even when custom agent definitions are unavailable. Persona agents return their handoff in Methods and never access Notion or GitBook. Coordinator saves exact prompts before dispatch and exact outputs after collection, then files the same stable-ID record in both destinations and verifies each independently. A failed or partial run still needs a record. Never mark pending records synced without a confirmed write and content check.

Keep project instructions scoped to this repository. Preserve existing round artifacts as historical evidence. Do not treat inherited test reports as verification of the current client. Michael owns persona selection, synthesis, and conclusions.

````

## docs/gitbook-metadata.md

SHA-256: 4E43EA6D1B31D015F56A61A488FF8D1A3B7BB9EC475A35F083CBA466BE43539D

````text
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

Rendered GitBook site URL: pending. Existing records supply repository and space mapping but no rendered URL. Once obtained, record the verified URL and access limits here and in a receipt. Until then, live pull/render checks remain pending; remote Git fetch/push provides the verified transport.
````

## docs/README.md

SHA-256: 981F9B2C94AB549340C60233975406FC33A8A2929F1175C8AE2B6A6BA27445E0

````text
# Writing and creation workflow

Version: 0.1. Navigation and workflow documentation; not an adopted research finding or completed manuscript.

## From question to manuscript

Before coordinator work, refresh and read the primary project metadata through [GitBook freshness and publication](gitbook-metadata.md). Repeat before dispatch; publish completed task changes afterward. Notion remains the archival mirror.

1. Michael defines the question, assignment, hypothesis and intended deliverable. Record unresolved choices instead of inventing answers.
2. Prepare sources with provenance, read scope, supporting and challenging evidence, and explicit exclusions. Follow [research preparation](persona-research.md).
3. Create or revise personas through [persona design](persona-design.md). Preserve baseline versions, distinguish attributed views from designed commitments and inference, calibrate changes, and obtain Michael's explicit adoption.
4. Freeze the assignment, shared source packet, adopted persona versions and exact dispatch prompts. Run fresh independent drafting instances with the restrictions in the dispatch prompt. Record configured restrictions separately from observed behavior.
5. Collect drafts after every blind draft finishes. Archive exact outputs and Methods, including failures. Michael evaluates arguments and decides synthesis; coordinator suggestions remain labeled proposals.
6. Save planning, outline and manuscript versions in `writing/`. Record source IDs and locators, Michael's decisions, changes from the prior version, and unresolved claims. Do not turn persona outputs into empirical evidence.
7. Review attribution, citations, objections and evidence limits. Record actual checks and their scope; preserve failed checks and earlier versions.
8. File exact artifacts using [Notion process filing](notion-process.md). Publish every new process record to GitBook by default using [structure and import format](gitbook-structure.md). Verify each destination before claiming synchronization or publication.

## Record destinations

Process records document how work was produced. Writing pages contain the resulting plans and prose. Discussion rounds retain their frozen inputs and independent outputs. Persona cards, prompts, templates and sources remain reusable project references.

No manuscript, actual roster, new research or fresh discussion round has been created by this structural update.
````

## docs/notion-process.md

SHA-256: 1658F9546EE812050495ED4AB95C8E1C1064131087F1396C9A406C2942783636

````text
# Notion and GitBook process filing

Destination: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48

GitBook destination: Process records space, `process/` in this repository, mapped by `gitbook-docs.yaml`. Every new task uses both destinations by default, including setup, research, persona creation/revision, writing, discussion rounds, verification, failures and decisions. Historical Notion imports are a separate coverage task.

The coordinator owns all writes. Drafting personas have no Notion or GitBook access and receive no process-page contents or peer outputs during blind rounds.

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
````

## docs/SUMMARY.md

SHA-256: 8EA229CF676B71518DB20935153656B961548F07833E39C8B7612275C2007C10

````text
# Workflow and methods

* [Workflow](README.md)
* [GitBook project metadata and freshness](gitbook-metadata.md)
* [Persona design](persona-design.md)
* [Research preparation](persona-research.md)
* [Notion and GitBook filing](notion-process.md)
* [GitBook structure and imports](gitbook-structure.md)
````

## overview/README.md

SHA-256: 849671C8969D16479C4C776C6E1BBF2765F7050833ACDAF85927658C1C7F4175

````text
# AI class persona project

Independent persona arguments support Michael's seminar project. Michael selects personas, adopts cards, and owns synthesis and conclusions. Current personas are temporary placeholders. Topic, hypothesis and final roster remain open.

## Reading the GitBook

- **Project:** overview, persona cards, reusable prompts, templates and source manifest.
- **Writing and creation process:** workflow and methods; chronological process records with provenance and exact evidence.
- **Writing:** planning documents, outlines, manuscript drafts and Michael's revisions.
- **Discussion rounds:** frozen historical assignments and independent drafts, organized by round.

Start with Workflow and methods. GitBook is the primary reference for this project's process, requirements and metadata. Coordinators refresh repository-backed metadata before work and dispatch, then publish completed changes through Git Sync. An hourly Codex heartbeat checks freshness and pending filing; rendered freshness remains unverified until an accessible site URL is recorded. The Notion process archive remains a required mirror at https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.

Historical test reports describe their original runs. They do not verify the current client or prove enforced persona isolation.
````

## process/SUMMARY.md

SHA-256: 392E73DE79ABAEFF812D0E3858B265F0F544D144A24AC118EDFFADD533C5907C

````text
# Process archive navigation

* [Process records](README.md)
* [GitBook primary metadata and recurring freshness](revision-2026-10-14-gitbook-primary.md)
* [Repository adoption (Notion source)](https://app.notion.com/p/3f9550ccf4a781848813f2e06ce3ad86)
* [Persona intake revision (Notion source)](https://app.notion.com/p/3f9550ccf4a78177a6abc33e2c60623c)

<!-- Notion import agent: add imported overview, manifest and record links here. Preserve existing entries. -->

* [Default Notion and GitBook filing](revision-2026-10-14-dual-process-filing.md)
* [Roberts / Dragonfly AI narratives source intake](source-intake-2026-10-14-roberts-dragonfly-ai.md)
* [Nine proposed composite personas](revision-2026-10-14-nine-composite-personas.md)
  * [Review roster](revision-2026-10-14-nine-composite-personas/roster-v0.1.md)
  * [Work and geopolitics exact archive](revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md)
  * [Institutions and truth exact archive](revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md)
  * [Environment, safety and human agency exact archive](revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md)
  * [Intake, audit and review plan exact archive](revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md)
  * [Confirmed filing receipt](revision-2026-10-14-nine-composite-personas-receipt.md)
  * [Whitespace check clarification](revision-2026-10-14-nine-composite-personas-whitespace-receipt.md)
* [Four candidate overlooked lenses](revision-2026-10-14-missed-lenses.md)
  * [Candidate review overview](revision-2026-10-14-missed-lenses/overview-v0.1.md)
  * [Exact prompt and research archive](revision-2026-10-14-missed-lenses/archive-v0.1.md)
  * [Filing receipt and Michael's later feedback](revision-2026-10-14-missed-lenses-receipt.md)
* [Twelve further lens alternatives and diagnostic prompt](revision-2026-10-14-more-missed-lenses.md)
  * [Candidate overview](revision-2026-10-14-more-missed-lenses/overview-v0.1.md)
  * [Exact research and new-session prompts](revision-2026-10-14-more-missed-lenses/archive-v0.1.md)

* [Deep persona and group library](revision-2026-10-14-persona-library.md)
````

## process/revision-2026-10-14-gitbook-primary/automation.json

SHA-256: DBFAD8C08B8419D63E65E35AA81ADEBA720AF7C36AEE78E2BCA21CA605DD185C

````text
{
  "prompt": "For this project only, maintain GitBook freshness in M:\\Coding_Projects\\ai_ap_outcomes. Follow repository AGENTS.md and docs/gitbook-metadata.md. Fetch origin/main before using process metadata; integrate incoming changes only with fast-forward and without overwriting local work. Reconcile pending filing receipts in Notion and GitBook. Publish only clearly attributed, completed coordinator documentation changes and their exact process archives; never stage unrelated edits or in-progress persona rounds, never force-push, and stop dependent work on conflicts. Verify remote publication commit and, when an authenticated rendered GitBook URL is recorded, read the actual site and compare affected content. Preserve separate Notion read-back, repository publication and live rendering statuses. Do not infer persona adoption or Michael's conclusions. Stay quiet while unchanged or non-actionable; notify only on meaningful incoming requirements changes, completed pending filing, failure, or required user action. Record changed artifacts and verification using the existing dual-filing workflow. If the same live GitBook access limitation persists, keep it pending without repeating notifications. Do not modify global agent settings or other projects.",
  "result": {
    "content": [
      {
        "type": "text",
        "text": "Created automation in the app."
      },
      {
        "type": "text",
        "text": "{\"automationId\":\"ai-persona-project-gitbook-sync\",\"mode\":\"create\",\"status\":\"ACTIVE\"}"
      }
    ],
    "isError": false
  }
}
````
