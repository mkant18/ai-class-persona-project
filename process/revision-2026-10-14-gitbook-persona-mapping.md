# revision-2026-10-14-gitbook-persona-mapping — persona library YAML v0.1

Date/timezone: 2026-10-14, America/New_York.
Kind: configuration/documentation revision.
Status: filing pending; receipt separate.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.
Repository/base: main, 1d68913601a1b2bbb3c0a2181f51ae9b8e23911c.

## Purpose and scope

Exact request: “update the gitbook-docs.yaml please, and then re-push to github and gitbooks”.

## Process and changes

Renamed existing space-personas display title to Personas and groups; preserved stable key, personas route, directory and all existing sections/spaces. Set content.language to en. Added comment identifying SUMMARY.md as individual-page navigation. Updated canonical structure documentation. Existing personas/SUMMARY.md includes all persona/group pages; YAML schema supports directory-level spaces rather than individual Markdown page nodes. No new space, visibility change, persona definition or adoption.

## Verification and limitations

Refreshed origin; HEAD...origin/main 0/0 at start. Loaded current official https://api.gitbook.com/gitbook-docs.yaml schema via HTTP, parsed both YAML files with installed js-yaml and validated with Ajv 2020. Schema validation passed, unique keys, exactly one site/section default, mapped directories and 71 persona SUMMARY targets passed. URI/custom-icon format validation disabled; no such fields changed. Task git diff --check passed. No installed/new dependency changes. Existing unrelated placeholder changes, incomplete round03 and untracked records preserved.

Publication uses established origin/main Git Sync route. GitBook rendered URL remains pending in canonical metadata; repository push does not prove rendered synchronization. No direct GitBook API connection available.

## Exact source and artifacts

Exact changed YAML, method documentation and navigation follow. Existing persona library and its filing receipt remain unchanged.

## gitbook-docs.yaml

````markdown
$schema: https://api.gitbook.com/gitbook-docs.yaml
version: 1
site:
  title: AI class persona project
  structure:
    - type: section
      key: section-project
      title: Project
      path: project
      default: true
      children:
        - type: space
          key: space-overview
          title: Overview
          path: overview
          default: true
          content:
            directory: ./overview
        - type: space
          key: space-personas
          title: Personas and groups
          path: personas
          content:
            # SUMMARY.md organizes persona homes, groups, dossiers and sources.
            directory: ./personas
            language: en
        - type: space
          key: space-prompts
          title: Prompts
          path: prompts
          content:
            directory: ./prompts
        - type: space
          key: space-templates
          title: Templates
          path: templates
          content:
            directory: ./templates
        - type: space
          key: space-sources
          title: Sources
          path: sources
          content:
            directory: ./sources
    - type: section
      key: section-process
      title: Writing and creation process
      path: process
      children:
        - type: space
          key: space-methods
          title: Workflow and methods
          path: methods
          default: true
          content:
            directory: ./docs
        - type: space
          key: space-process-records
          title: Process records
          path: records
          content:
            directory: ./process
    - type: section
      key: section-writing
      title: Writing
      path: writing
      children:
        - type: space
          key: space-manuscript
          title: Plans, drafts and revisions
          path: manuscript
          default: true
          content:
            directory: ./writing
    - type: section
      key: section-rounds
      title: Discussion rounds
      path: rounds
      children:
        - type: space
          key: space-round01
          title: Round 01
          path: round01
          default: true
          content:
            directory: ./rounds/round01
        - type: space
          key: space-round02
          title: Round 02
          path: round02
          content:
            directory: ./rounds/round02
````

## docs/gitbook-structure.md

````markdown
# GitBook structure and import format v0.1

`gitbook-docs.yaml` defines four sections. Space keys identify existing destinations; preserve them when importing. Overview uses `overview/` to avoid recursively importing the whole repository twice.

| Section | Space | Repository directory |
| --- | --- | --- |
| Project | Overview | `overview/` |
| Project | Personas and groups | `personas/` |
| Project | Prompts | `prompts/` |
| Project | Templates | `templates/` |
| Project | Sources | `sources/` |
| Writing and creation process | Workflow and methods | `docs/` |
| Writing and creation process | Process records | `process/` |
| Writing | Plans, drafts and revisions | `writing/` |
| Discussion rounds | Round 01 / Round 02 | `rounds/round01/` / `rounds/round02/` |

## Import placement

The existing `space-personas` key and `personas` route cover the complete English-language persona library. `personas/SUMMARY.md` supplies individual persona homes, group pages, dossiers, claim ledgers, source registers, candidates and historical placeholders. Pages are navigation entries within this space, not separate YAML space nodes; preserve the key and route when updating the library.

Import the Notion process parent as `process/notion-process-overview.md`. Import each child as `process/notion/<stable-record-id>.md`; use `notion-<page-id>` when no stable ID exists. Preserve source titles. Keep historical Pi, council and host options as historical records, not current operating instructions. Framework, tests, setup, persona revisions, verification and decisions belong in Process records.

Import exact fetched source bodies separately under `process/notion/raw/<page-id>.md`, with fetch date and coverage limits. These are exact exports of returned content, not claims of native Notion byte fidelity. Preserve embedded code and artifact contents literally. If unsupported blocks, truncation, unavailable attachments or copyright limits prevent completeness, record the omission. Do not silently repair malformed original code fences in the exact export.

Use readable Markdown for imported record pages: one H1, provenance metadata, then **Purpose and scope**, **Process and changes**, **Decisions and status**, **Verification and limitations**, and **Exact source and artifacts**. Link the exact export and related records. Preserve dates and distinguish historical facts, current verified observations, Michael's explicit decisions, proposals and unknowns. A summary never substitutes for exact artifacts.

`process/notion/import-manifest.md` maps every source page ID/URL/title/parent to its destination, fetch date, source last-edited date, SHA-256, coverage status and GitBook verification status. Include inaccessible children and attachments as pending entries. An unchanged page ID and hash is skipped on rerun; changed content gets a new version with a supersession link, preserving earlier exports and historical rounds.

Use `process/SUMMARY.md` for the process archive navigation. Link imported records chronologically, retaining useful groups for setup, persona creation/revision, rounds, verification, decisions and historical options. Avoid duplicating frozen round files or replacing current persona cards with historical Notion versions.

## Publication and verification

Readability improvements apply to imported record pages, never to exact archived prompts or outputs. Use relative links within each space; retain source URLs and use verified GitBook URLs for cross-space links where necessary. Do not assume links outside a space directory resolve in the rendered site.

Keep publication visibility aligned with the private source project. Do not expose credentials or unrelated private material; identify redactions and archive limits. Verify YAML against GitBook's schema, directory existence, navigation, provenance mappings, code blocks, links and literal artifact preservation. A commit/push confirms repository publication; it does not prove GitBook has rendered or synchronized. Record live GitBook inspection separately.
````

## process/SUMMARY.md

````markdown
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
* [GitBook persona-library YAML mapping](revision-2026-10-14-gitbook-persona-mapping.md)
````

## Filing recovery

Notion sync: pending write/read-back. GitBook repository publication: pending commit/push. Live GitBook verification: unavailable until rendered URL/access supplied. Final receipt supersedes pending statuses without changing frozen record.
