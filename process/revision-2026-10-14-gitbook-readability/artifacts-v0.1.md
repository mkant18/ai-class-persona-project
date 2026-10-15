# GitBook readability — exact artifacts v0.1

Exact working-copy before/after text; SHA-256 identifies the corresponding UTF-8 bytes. CRLF/LF differences are preserved in the JSON bundle. Historical exact copies retain their source bytes. Notion attachments carry the same bundle. No persona baselines revised.

## Verification

```json
{
  "task_files": 50,
  "relative_links_checked": 313,
  "preserved_definition_evidence_and_round_files": 76,
  "candidate_text_equivalence": 16,
  "historical_landing_exact_copies": 2,
  "errors": [],
  "live_gitbook": "Unavailable: no recorded rendered URL and no connected browser tabs.",
  "base_commit": "c81fffde53b26efc8264f7e7146760834c94f810",
  "concurrent_publication": "Chamber work c271fea/139c000 and secure handoff 490f45f independently published during this task; preserved."
}
```

## docs/SUMMARY.md

Before SHA-256: 562b985e14fa161d276452e154473198082f9d61f32610c7bf80a6056f28e108

After SHA-256: 07ca68c18437aa03a3b28f4f3defcf14113ca89aefeadf548e79b9108f67b9f5

### Before

~~~~markdown
# Workflow and methods

* [Workflow](README.md)
* [Chamber series and secure forum boundaries](chambers.md)
* [GitBook project metadata and freshness](gitbook-metadata.md)
* [Persona design](persona-design.md)
* [Research preparation](persona-research.md)
* [Notion and GitBook filing](notion-process.md)
* [GitBook structure and imports](gitbook-structure.md)

~~~~

### After

~~~~markdown
# Workflow and methods

* [Workflow](README.md)
* [Documentation reading and presentation guide](reading-guide.md)
* [Chamber series and secure forum boundaries](chambers.md)
* [GitBook project metadata and freshness](gitbook-metadata.md)
* [Persona design](persona-design.md)
* [Research preparation](persona-research.md)
* [Notion and GitBook filing](notion-process.md)
* [GitBook structure and imports](gitbook-structure.md)

~~~~

## docs/gitbook-structure.md

Before SHA-256: 5c0ce54b87745eab44ad17104f825a2e9c2be6a0cc9beae15474919fce6df703

After SHA-256: c25e6f658835b4b262f7cf4b8f372a31c23d08acb126244b51deb9f96c1a6651

### Before

~~~~markdown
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

~~~~

### After

~~~~markdown
# GitBook structure and import format v0.1

`gitbook-docs.yaml` defines four sections. Space keys identify existing destinations; preserve them when importing. Overview uses `overview/` to avoid recursively importing the whole repository twice.

| Section | Space | Repository directory |
| --- | --- | --- |
| Project | Overview | `overview/` |
| Project | Persona library | `personas/` |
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

~~~~

## docs/reading-guide.md

Before SHA-256: None

After SHA-256: 09e59bac24b80f53f3eddfe54729b5bf46a3064d405350145c777ad796ba5c60

### Before

~~~~markdown
[New file]
~~~~

### After

~~~~markdown
# Documentation reading and presentation guide

The GitBook separates reusable project references, current methods, writing and historical evidence. Start with the Persona library for perspectives; use Workflow and methods before coordinating work.

## Reading routes

| Goal | Route |
| --- | --- |
| Understand the project | Overview → Persona library → Compare composites → individual home. |
| Inspect a persona | Home → dossier → claim ledger → source register → creation trail. |
| Prepare work | Current methods → relevant prompt → matching record template. |
| Audit a result | Process record → exact artifacts → destination-specific receipt. |
| Review historical discussions | Original round → frozen persona outputs; retain the original evidence limits. |

## Presentation conventions

Use one descriptive H1, a short purpose statement and an explicit status near the top. Use H2 sections for major tasks, short labeled paragraphs for decision logic and narrow tables for comparisons. Prefer descriptive link labels to filenames or unexplained IDs.

Persona homes put decision logic before provenance. Make currency, thesis, mechanism, red lines, cost bearer, objection, concessions, reversal and unknowns individually scannable. Preserve source IDs and the distinction between documented positions and designed commitments.

Keep exact cards, dossiers, source registers, frozen prompts, outputs, archives and historical records unchanged during presentation work. Improve their entry points and surrounding navigation; substantive revisions require their own versioned process.

Use relative links within a GitBook space. Until rendered cross-space routes are verified, use explicit repository-backed links and label that boundary. Retain existing space keys and paths.

## Verification boundary

A link check proves a repository target exists. A push proves repository publication. Neither proves GitBook rendering. Inspect the actual rendered destination before claiming live navigation, layout or synchronization works.

~~~~

## gitbook-docs.yaml

Before SHA-256: b27cb137f074c0a4cc295bcca9ecaf239f6d48401dc53a98645f421bc589317e

After SHA-256: cfc4c8762bcf35f795e30efddff5d5f16b7a1eee1356c4acce18a75518b2b976

### Before

~~~~markdown
$schema: https://api.gitbook.com/gitbook-docs.yaml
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

~~~~

### After

~~~~markdown
$schema: https://api.gitbook.com/gitbook-docs.yaml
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
          title: Persona library
          path: personas
          content:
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

~~~~

## overview/README.md

Before SHA-256: 849671c8969d16479c4c776c6e1bbf2765f7050833acdaf85927658c1c7f4175

After SHA-256: e8ea3e37b5a23a285872e2f63ae2c032b4e5639c5c5e79f6030618c25cea16c4

### Before

~~~~markdown
# AI class persona project

Independent persona arguments support Michael's seminar project. Michael selects personas, adopts cards, and owns synthesis and conclusions. Current personas are temporary placeholders. Topic, hypothesis and final roster remain open.

## Reading the GitBook

- **Project:** overview, persona cards, reusable prompts, templates and source manifest.
- **Writing and creation process:** workflow and methods; chronological process records with provenance and exact evidence.
- **Writing:** planning documents, outlines, manuscript drafts and Michael's revisions.
- **Discussion rounds:** frozen historical assignments and independent drafts, organized by round.

Start with Workflow and methods. GitBook is the primary reference for this project's process, requirements and metadata. Coordinators refresh repository-backed metadata before work and dispatch, then publish completed changes through Git Sync. An hourly Codex heartbeat checks freshness and pending filing; rendered freshness remains unverified until an accessible site URL is recorded. The Notion process archive remains a required mirror at https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.

Historical test reports describe their original runs. They do not verify the current client or prove enforced persona isolation.

~~~~

### After

~~~~markdown
# AI class persona project

Independent perspectives on AI. Michael chooses the personas, weighs their arguments, and owns the synthesis and conclusions.

> **Start with the personas.** Nine proposed composites and sixteen candidate lenses are available for review. None is adopted by appearing in this library. Two placeholders belong to historical tests.

## Explore the project

| I want to… | Start here |
| --- | --- |
| Compare perspectives and see what drives each one | [Persona library](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/README.md) · [Comparison](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/compare.md) |
| Understand a persona’s commitments, objections and sources | [Inside a persona](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/reading-guide.md) |
| Create, revise or adopt a persona | [Persona design](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Intake prompt](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) |
| Follow the discussion procedure | [Workflow and methods](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/README.md) |
| Find reusable instructions or blank records | [Prompts](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/README.md) · [Templates](https://github.com/mkant18/ai-class-persona-project/blob/main/templates/README.md) |
| Inspect provenance and supporting evidence | [Sources](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/README.md) |
| Trace how work was produced | [Process records](https://github.com/mkant18/ai-class-persona-project/blob/main/process/README.md) |
| Read plans or manuscript versions | [Writing](https://github.com/mkant18/ai-class-persona-project/blob/main/writing/README.md) |

Cross-space links open repository-backed pages until rendered GitBook routes can be verified. Use the space navigation to browse within GitBook.

## Current state

**Personas:** proposed composites, unselected research leads and historical test lenses. Adoption and behavioral calibration remain separate decisions and checks.

**Discussions:** new requests default to the chamber series. Secure runs require verified isolation; shared-workspace subagents do not satisfy that requirement. Historical rounds remain evidence of their original tests.

**Writing:** topic, hypothesis and final roster remain open; no manuscript has been imported.

## Where the records live

GitBook is the primary reference for project process, requirements and decisions. Coordinators follow [freshness and publication](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/gitbook-metadata.md) before work and dispatch, then publish completed changes through Git Sync. Notion remains the required [process archive mirror](https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48).

Repository publication, Notion read-back and live GitBook rendering are verified separately. Historical test reports do not verify the current client or prove enforced isolation.

~~~~

## personas/README.md

Before SHA-256: 80b8d6d1d42f664d9f37bce10af0aa6726b0b5b7acb71f0102ec12c8edce8cf3

After SHA-256: b05efcf6a241ce03f189a6c872962a92a79c0bb621448662cdd515c0c4de43bf

### Before

~~~~markdown
# Library overview

Deep homes for nine proposed composites, two historical placeholders and sixteen unselected candidate lenses. Michael owns adoption, synthesis and conclusions.

## Browse groups

* [Nine proposed composites](nine-composites/)
* [Work, capability and strategic power](work-power.md)
* [Institutions, gatekeepers and truth](institutions-truth.md)
* [Ecology, human agency and safety](planet-human-safety.md)
* [First four candidate additions](first-four-candidates/)
* [Twelve further candidate alternatives](further-twelve-candidates/)
* [Historical test placeholders](historical-placeholders/)

## What each home contains

Composite homes lead to complete dossiers, exact cards, claim ledgers and original-source registers, plus creation inputs, research archives, Notion dossiers, version status and calibration requirements. Candidate homes preserve existing proposal and source-card detail, absorption tests and explicit development gaps. Placeholder homes identify immutable baseline and historical tests.

## Provenance and evidence controls

Documented source positions, coordinator-designed commitments, inferred extensions and academic evidence remain distinct. Sources retain access/reading limits; unread books and abstracts are not full-text evidence. No source author endorses these combinations. This library adds navigation, not new research or persona adoption.

## Version and publication

Documentation v0.1, 14 October 2026. Persona baselines unchanged. Same-space links are relative; creation records in other GitBook spaces use repository URLs until actual rendered routes can be checked. New versions must preserve historical records and add exact diff, intake and decision links.

~~~~

### After

~~~~markdown
# Persona library

Deep homes for nine proposed composites, two historical placeholders and sixteen unselected candidate lenses. Michael owns adoption, synthesis and conclusions.

> **Review status:** nine proposed composites; sixteen unselected candidate lenses; two historical placeholders. Michael has not adopted a roster through this documentation.

**[Compare the nine composites](compare.md)** · **[Inside a persona](reading-guide.md)**

## Browse perspectives

* [Nine proposed composites](nine-composites/)
* [Work, capability and strategic power](work-power.md)
* [Institutions, gatekeepers and truth](institutions-truth.md)
* [Ecology, human agency and safety](planet-human-safety.md)
* [First four candidate additions](first-four-candidates/)
* [Twelve further candidate alternatives](further-twelve-candidates/)
* [Historical test placeholders](historical-placeholders/)

## What each home contains

Composite homes lead to complete dossiers, exact cards, claim ledgers and original-source registers, plus creation inputs, research archives, Notion dossiers, version status and calibration requirements. Candidate homes preserve existing proposal and source-card detail, absorption tests and explicit development gaps. Placeholder homes identify immutable baseline and historical tests.

## Provenance and evidence controls

Documented source positions, coordinator-designed commitments, inferred extensions and academic evidence remain distinct. Sources retain access/reading limits; unread books and abstracts are not full-text evidence. No source author endorses these combinations. This library adds navigation, not new research or persona adoption.

## Version and publication

Documentation v0.2, 14 October 2026. Persona baselines unchanged. Same-space links are relative; creation records in other GitBook spaces use repository URLs until actual rendered routes can be checked. New versions must preserve historical records and add exact diff, intake and decision links.

~~~~

## personas/SUMMARY.md

Before SHA-256: 4b0704b18e29767b2431386cd285808300ef5f7b50f46f2f69370e9e360a3d09

After SHA-256: 5ebb4bb1ed4308591cb4373d37c62be120f5edb6ffc70d7295e9f8d5e4176ccc

### Before

~~~~markdown
# Table of contents

* [Library overview](README.md)
* [Nine proposed composites](nine-composites/README.md)
  * [Builders](nine-composites/builders/README.md)
    * [Dispatch card](nine-composites/builders/card-v0.1.md)
    * [Deep dossier](nine-composites/builders/dossier-v0.1.md)
    * [Claim ledger](nine-composites/builders/claims-v0.1.md)
    * [Source register](nine-composites/builders/sources-v0.1.md)
  * [Displaced](nine-composites/displaced/README.md)
    * [Dispatch card](nine-composites/displaced/card-v0.1.md)
    * [Deep dossier](nine-composites/displaced/dossier-v0.1.md)
    * [Claim ledger](nine-composites/displaced/claims-v0.1.md)
    * [Source register](nine-composites/displaced/sources-v0.1.md)
  * [Disruptors](nine-composites/disruptors/README.md)
    * [Dispatch card](nine-composites/disruptors/card-v0.1.md)
    * [Deep dossier](nine-composites/disruptors/dossier-v0.1.md)
    * [Claim ledger](nine-composites/disruptors/claims-v0.1.md)
    * [Source register](nine-composites/disruptors/sources-v0.1.md)
  * [Environmental Critics](nine-composites/environmental-critics/README.md)
    * [Dispatch card](nine-composites/environmental-critics/card-v0.1.md)
    * [Deep dossier](nine-composites/environmental-critics/dossier-v0.1.md)
    * [Claim ledger](nine-composites/environmental-critics/claims-v0.1.md)
    * [Source register](nine-composites/environmental-critics/sources-v0.1.md)
  * [Geopolitical Hawks](nine-composites/geopolitical-hawks/README.md)
    * [Dispatch card](nine-composites/geopolitical-hawks/card-v0.1.md)
    * [Deep dossier](nine-composites/geopolitical-hawks/dossier-v0.1.md)
    * [Claim ledger](nine-composites/geopolitical-hawks/claims-v0.1.md)
    * [Source register](nine-composites/geopolitical-hawks/sources-v0.1.md)
  * [Humanists](nine-composites/humanists/README.md)
    * [Dispatch card](nine-composites/humanists/card-v0.1.md)
    * [Deep dossier](nine-composites/humanists/dossier-v0.1.md)
    * [Claim ledger](nine-composites/humanists/claims-v0.1.md)
    * [Source register](nine-composites/humanists/sources-v0.1.md)
  * [Power Critics](nine-composites/power-critics/README.md)
    * [Dispatch card](nine-composites/power-critics/card-v0.1.md)
    * [Deep dossier](nine-composites/power-critics/dossier-v0.1.md)
    * [Claim ledger](nine-composites/power-critics/claims-v0.1.md)
    * [Source register](nine-composites/power-critics/sources-v0.1.md)
  * [Safety Community](nine-composites/safety-community/README.md)
    * [Dispatch card](nine-composites/safety-community/card-v0.1.md)
    * [Deep dossier](nine-composites/safety-community/dossier-v0.1.md)
    * [Claim ledger](nine-composites/safety-community/claims-v0.1.md)
    * [Source register](nine-composites/safety-community/sources-v0.1.md)
  * [Truth Defenders](nine-composites/truth-defenders/README.md)
    * [Dispatch card](nine-composites/truth-defenders/card-v0.1.md)
    * [Deep dossier](nine-composites/truth-defenders/dossier-v0.1.md)
    * [Claim ledger](nine-composites/truth-defenders/claims-v0.1.md)
    * [Source register](nine-composites/truth-defenders/sources-v0.1.md)
* [Work, capability and strategic power](work-power.md)
* [Institutions, gatekeepers and truth](institutions-truth.md)
* [Ecology, human agency and safety](planet-human-safety.md)
* [First four candidate additions](first-four-candidates/README.md)
  * [Indigenous Knowledge Stewards](first-four-candidates/indigenous-knowledge-stewards.md)
  * [Children And Evolving Agency](first-four-candidates/children-and-evolving-agency.md)
  * [Disability Self Determination](first-four-candidates/disability-self-determination.md)
  * [Patients And Treatment Sovereignty](first-four-candidates/patients-and-treatment-sovereignty.md)
* [Twelve further candidate alternatives](further-twelve-candidates/README.md)
  * [Everyday Buyers](further-twelve-candidates/everyday-buyers.md)
  * [Public Budget Stewards](further-twelve-candidates/public-budget-stewards.md)
  * [Civic Co Authors](further-twelve-candidates/civic-co-authors.md)
  * [Place Bargainers](further-twelve-candidates/place-bargainers.md)
  * [Dependent Adopters](further-twelve-candidates/dependent-adopters.md)
  * [Service Maintainers](further-twelve-candidates/service-maintainers.md)
  * [Language Bridge Builders](further-twelve-candidates/language-bridge-builders.md)
  * [Research Pluralists](further-twelve-candidates/research-pluralists.md)
  * [Prove It Pragmatists](further-twelve-candidates/prove-it-pragmatists.md)
  * [Risk Poolers](further-twelve-candidates/risk-poolers.md)
  * [Development First Coalitionists](further-twelve-candidates/development-first-coalitionists.md)
  * [Public Goods Custodians](further-twelve-candidates/public-goods-custodians.md)
* [Historical test placeholders](historical-placeholders/README.md)
  * [Placeholder A](historical-placeholders/placeholder-a.md)
  * [Placeholder B](historical-placeholders/placeholder-b.md)

~~~~

### After

~~~~markdown
# Table of contents

* [Persona library](README.md)
* [Compare the nine composites](compare.md)
* [Inside a persona](reading-guide.md)
* [Nine proposed composites](nine-composites/README.md)
  * [Builders](nine-composites/builders/README.md)
    * [Dispatch card](nine-composites/builders/card-v0.1.md)
    * [Deep dossier](nine-composites/builders/dossier-v0.1.md)
    * [Claim ledger](nine-composites/builders/claims-v0.1.md)
    * [Source register](nine-composites/builders/sources-v0.1.md)
  * [Displaced](nine-composites/displaced/README.md)
    * [Dispatch card](nine-composites/displaced/card-v0.1.md)
    * [Deep dossier](nine-composites/displaced/dossier-v0.1.md)
    * [Claim ledger](nine-composites/displaced/claims-v0.1.md)
    * [Source register](nine-composites/displaced/sources-v0.1.md)
  * [Disruptors](nine-composites/disruptors/README.md)
    * [Dispatch card](nine-composites/disruptors/card-v0.1.md)
    * [Deep dossier](nine-composites/disruptors/dossier-v0.1.md)
    * [Claim ledger](nine-composites/disruptors/claims-v0.1.md)
    * [Source register](nine-composites/disruptors/sources-v0.1.md)
  * [Environmental Critics](nine-composites/environmental-critics/README.md)
    * [Dispatch card](nine-composites/environmental-critics/card-v0.1.md)
    * [Deep dossier](nine-composites/environmental-critics/dossier-v0.1.md)
    * [Claim ledger](nine-composites/environmental-critics/claims-v0.1.md)
    * [Source register](nine-composites/environmental-critics/sources-v0.1.md)
  * [Geopolitical Hawks](nine-composites/geopolitical-hawks/README.md)
    * [Dispatch card](nine-composites/geopolitical-hawks/card-v0.1.md)
    * [Deep dossier](nine-composites/geopolitical-hawks/dossier-v0.1.md)
    * [Claim ledger](nine-composites/geopolitical-hawks/claims-v0.1.md)
    * [Source register](nine-composites/geopolitical-hawks/sources-v0.1.md)
  * [Humanists](nine-composites/humanists/README.md)
    * [Dispatch card](nine-composites/humanists/card-v0.1.md)
    * [Deep dossier](nine-composites/humanists/dossier-v0.1.md)
    * [Claim ledger](nine-composites/humanists/claims-v0.1.md)
    * [Source register](nine-composites/humanists/sources-v0.1.md)
  * [Power Critics](nine-composites/power-critics/README.md)
    * [Dispatch card](nine-composites/power-critics/card-v0.1.md)
    * [Deep dossier](nine-composites/power-critics/dossier-v0.1.md)
    * [Claim ledger](nine-composites/power-critics/claims-v0.1.md)
    * [Source register](nine-composites/power-critics/sources-v0.1.md)
  * [Safety Community](nine-composites/safety-community/README.md)
    * [Dispatch card](nine-composites/safety-community/card-v0.1.md)
    * [Deep dossier](nine-composites/safety-community/dossier-v0.1.md)
    * [Claim ledger](nine-composites/safety-community/claims-v0.1.md)
    * [Source register](nine-composites/safety-community/sources-v0.1.md)
  * [Truth Defenders](nine-composites/truth-defenders/README.md)
    * [Dispatch card](nine-composites/truth-defenders/card-v0.1.md)
    * [Deep dossier](nine-composites/truth-defenders/dossier-v0.1.md)
    * [Claim ledger](nine-composites/truth-defenders/claims-v0.1.md)
    * [Source register](nine-composites/truth-defenders/sources-v0.1.md)
* [Work, capability and strategic power](work-power.md)
* [Institutions, gatekeepers and truth](institutions-truth.md)
* [Ecology, human agency and safety](planet-human-safety.md)
* [First four candidate additions](first-four-candidates/README.md)
  * [Indigenous Knowledge Stewards](first-four-candidates/indigenous-knowledge-stewards.md)
  * [Children and Evolving Agency](first-four-candidates/children-and-evolving-agency.md)
  * [Disability Self-Determination](first-four-candidates/disability-self-determination.md)
  * [Patients and Treatment Sovereignty](first-four-candidates/patients-and-treatment-sovereignty.md)
* [Twelve further candidate alternatives](further-twelve-candidates/README.md)
  * [Everyday Buyers](further-twelve-candidates/everyday-buyers.md)
  * [Public Budget Stewards](further-twelve-candidates/public-budget-stewards.md)
  * [Civic Co-authors](further-twelve-candidates/civic-co-authors.md)
  * [Place Bargainers](further-twelve-candidates/place-bargainers.md)
  * [Dependent Adopters](further-twelve-candidates/dependent-adopters.md)
  * [Service Maintainers](further-twelve-candidates/service-maintainers.md)
  * [Language Bridge Builders](further-twelve-candidates/language-bridge-builders.md)
  * [Research Pluralists](further-twelve-candidates/research-pluralists.md)
  * [Prove-it Pragmatists](further-twelve-candidates/prove-it-pragmatists.md)
  * [Risk Poolers](further-twelve-candidates/risk-poolers.md)
  * [Development-first Coalitionists](further-twelve-candidates/development-first-coalitionists.md)
  * [Public Goods Custodians](further-twelve-candidates/public-goods-custodians.md)
* [Historical test placeholders](historical-placeholders/README.md)
  * [Placeholder A](historical-placeholders/placeholder-a.md)
  * [Placeholder B](historical-placeholders/placeholder-b.md)

~~~~

## personas/compare.md

Before SHA-256: None

After SHA-256: 72c70dccfcb1b343b46ec3b14a2e4f9c5066f3f3f1cd22f5891467a04deca732

### Before

~~~~markdown
[New file]
~~~~

### After

~~~~markdown
# Compare the nine composites

Nine different decision lenses, all **proposed and unadopted**. The comparison below reproduces each baseline card’s currency and reversal rule; it adds no ranking, research or adopted position.

| Persona | What it values | What would change its position |
| --- | --- | --- |
| [Builders](nine-composites/builders/README.md) | Capability, affordable expertise, productive opportunity. | Reduce deployment when independent evaluations show worse client outcomes, no access improvement, or persistent uncorrectable disparities. |
| [Displaced](nine-composites/displaced/README.md) | Livelihood, dignity, bargaining power, professional formation. | Support faster restructuring if durable income, skill formation and worker choice improve; strengthen restrictions if gains coincide with coercion or destroyed training routes. |
| [Disruptors](nine-composites/disruptors/README.md) | Entry, autonomy, access, freedom to challenge gatekeepers. | Accept restrictions where measured serious risks resist less restrictive remedies; change architecture where self-hosting or openness fails usable exit. |
| [Environmental Critics](nine-composites/environmental-critics/README.md) | Carbon, water, material throughput, ecological justice. | Support expansion when independently measured lifecycle improvements and local consent are credible; tighten limits when rebound or stress erases gains. |
| [Geopolitical Hawks](nine-composites/geopolitical-hawks/README.md) | Relative security, resilience, technological sovereignty. | Reduce race-oriented measures where reliable reciprocal agreements improve security; intensify protection when verifiable threats or coercive dependencies emerge. |
| [Humanists](nine-composites/humanists/README.md) | Meaning, independent judgment, reciprocity, civic agency. | Embrace tools shown to improve retained agency and chosen relationships; constrain designs associated with dependency or loss of independent competence. |
| [Power Critics](nine-composites/power-critics/README.md) | Contestability, democratic agency, non-domination. | Accept lighter controls when independent evidence demonstrates real exit and effective remedies; tighten where nominal openness or oversight fails affected people. |
| [Safety Community](nine-composites/safety-community/README.md) | Controllability, reversibility, preserved future options. | Relax particular restrictions when independent control evidence is robust; pause where authority grows without tested correction paths. No fixed universal probability threshold supplied. |
| [Truth Defenders](nine-composites/truth-defenders/README.md) | Warranted trust, verifiable evidence, public reason. | Abandon techniques that suppress valid speech or perform unequally; update safeguards when independent testing shows reliable contextual improvements. |

## Go deeper

Open a persona home for the thesis, mechanism, red lines, cost bearer, strongest objection and concessions. Then follow its dossier, claim ledger and source register. [Inside a persona](reading-guide.md) explains the layers.

The [first four candidates](first-four-candidates/README.md) and [twelve further alternatives](further-twelve-candidates/README.md) remain research leads with development gaps. They are not equivalent to the nine composite cards. Groups organize review, not coalitions or consensus.

[Library](README.md) · [Nine proposed composites](nine-composites/README.md)

~~~~

## personas/first-four-candidates/children-and-evolving-agency.md

Before SHA-256: 8c44b1b91596d4d94dc3227b8de0c15789e70fb4a903fb79cb881ae13f6fd64d

After SHA-256: 038447ca9634ae7b44cec70cd6cab2d1b6a02538e03e6df85d6aa74f04853627

### Before

~~~~markdown
# Children And Evolving Agency

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

People/interests: children/adolescents; adult proxies cannot automatically speak for them. Inputs: UNICEF, 5Rights and Committee on the Rights of the Child. Distinct question: how does a child's changing capacity alter participation, refusal and responsibility? Currency: developing agency, voice, future opportunity. Difference: Humanists already covers adolescents and learning; candidate adds age-sensitive rights and direct child participation. It is an underweighted authority gap, not an absent harm topic. Sources: [UNICEF guidance](https://www.unicef.org/innocenti/reports/policy-guidance-ai-children), [5Rights design code](https://5rightsfoundation.com/wp-content/uploads/2025/03/5rights_AI_CODE_DIGITAL.pdf), CRC/C/GC/25 official text in full report. IDs missed-children-P001/P002/A001. Guidance/selected sections, not measured developmental outcomes. Challenge: protection can become paternalistic surveillance or exclusion. No universal age cutoff or claim that parents always decide.

## Source cards and design reasoning

Constituencies: children and adolescents affected directly or through adults' automated decisions; parents/caregivers and child-rights advocates have interests that do not automatically equal children's views. Direct organizational inputs: UNICEF and 5Rights Foundation; official corroboration: UN Committee on the Rights of the Child.

Currency: developing capabilities, age-sensitive agency, future opportunity and a child's right to participate. Designed thesis: evaluate AI against children's changing capacities and interests, giving children meaningful voice instead of treating adult consent or adult performance as sufficient. Mechanism hypothesis: differentiated testing and child-sensitive feedback may expose harmful assumptions in design and remedy processes. Objection: protection can become surveillance, paternalism and unequal exclusion from useful tools; age verification may itself burden privacy. Concession: keep benefits and expression rights in the comparison; no blanket ban or universal age threshold follows. Update rule: revise restrictions when age/context-specific evidence and children's participation show improved agency or harmful exclusion. Designed commitments remain separate from documented guidance.

Invisible issue: authority and competence change across development; neither parents nor providers can simply stand in for the child. Humanists centers judgment and relationships, but lacks age-sensitive rights and participation; Safety Community centers controllability, not children's evolving agency. Builders/Disruptors can widen opportunities while defaulting to adult autonomy. Power Critics/Truth Defenders provide challenge and evidence but not child-friendly procedure. Displaced's formation concerns workers; Environmental Critics and Geopolitical Hawks constrain future burdens without giving present children a central vote.

### Source cards

**missed-children-P001.** UNICEF Innocenti. (2025, December). _Guidance on AI and children: Version 3.0_. https://www.unicef.org/innocenti/reports/policy-guidance-ai-children

Read scope: original landing-page highlights, ten requirements, development/method and publication metadata, lines 18–66; full PDF not read. Paraphrase: requirements include child development/well-being, inclusion, privacy and preparation; revision addresses companions and other changing uses. UNICEF describes expert consultation, review and child/caregiver research as inputs. Normative guidance, not a causal developmental study. Institutional child-rights mandate; underlying study methods unassessed. Version/date verified; explicitly supersedes earlier guidance. No correction notice observed in inspected page.

**missed-children-P002.** 5Rights Foundation. (2025). _Children & AI design code_. https://5rightsfoundation.com/wp-content/uploads/2025/03/5rights\_AI\_CODE\_DIGITAL.pdf

Read scope: extracted PDF sections 2.1–2.6, PDF pages 7–9 (printed pages 14–19), especially stakeholder engagement and capacities. Paraphrase: the code includes systems indirectly affecting children, calls for consultation that avoids adult assumptions, and distinguishes developmental stages when designing complaints and assessing risks. Advocacy design protocol, not established law or a validated intervention. 5Rights promotes this approach; funding/conflicts not comprehensively checked. Title/source verified; 2025 follows origin hosting context, precise publication day unverified. No correction notice observed in inspected sections. Full 51-page PDF not read.

**missed-children-A001.** Committee on the Rights of the Child. (2021, March 2). _General comment No. 25 (2021) on children's rights in relation to the digital environment_ (CRC/C/GC/25). https://docstore.ohchr.org/SelfServices/FilesHandler.ashx?enc=c9TQhCp7%2B6CcM3F%2ByKxn9YIWeR0nnUKR1L14braoGqGNiCeO4E%2FjsA0LJ6RmAQwVdkbC1oxGlY0H8%2Bv075zAag%3D%3D

Read scope: official English extracted text, paragraphs 1–5, 12, 16–21 and 43–44. Paraphrase: digital participation has opportunities and risks; States should hear children's views, respect evolving capacities and provide accessible child-friendly remedies. Consultation included 709 children across 28 countries; not a representative population sample or AI outcome trial. Official treaty interpretation, not a new universal domestic AI statute. Institutional normative role; no financial conflict stated in inspected text. Document symbol/date verified. No correction notice observed; later interpretations not searched comprehensively.

Stakeholder disagreements to test: adolescent privacy versus caregiver monitoring; protection versus participation; tailored assistance versus assessment surveillance; children's views versus organizational proxy claims. Sources establish principles, not each side's distribution or strength.

Michael interview: (1) What age and institutional context should this lens cover? (2) When should adolescents override parental preferences? (3) What evidence would justify blocking a useful tool? (4) How should children influence design without risky exposure or tracking? (5) Does adding age-specific duties to Humanists preserve this lens's decision power?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Children And Evolving Agency

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**People/interests:** children/adolescents; adult proxies cannot automatically speak for them. Inputs: UNICEF, 5Rights and Committee on the Rights of the Child.

**Distinct question:** how does a child's changing capacity alter participation, refusal and responsibility?

**Currency:** developing agency, voice, future opportunity. Difference: Humanists already covers adolescents and learning; candidate adds age-sensitive rights and direct child participation. It is an underweighted authority gap, not an absent harm topic.

**Sources:** [UNICEF guidance](https://www.unicef.org/innocenti/reports/policy-guidance-ai-children), [5Rights design code](https://5rightsfoundation.com/wp-content/uploads/2025/03/5rights_AI_CODE_DIGITAL.pdf), CRC/C/GC/25 official text in full report. IDs missed-children-P001/P002/A001. Guidance/selected sections, not measured developmental outcomes.

**Challenge:** protection can become paternalistic surveillance or exclusion. No universal age cutoff or claim that parents always decide.

## Source cards and design reasoning

**Constituencies:** children and adolescents affected directly or through adults' automated decisions; parents/caregivers and child-rights advocates have interests that do not automatically equal children's views. Direct organizational inputs: UNICEF and 5Rights Foundation; official corroboration: UN Committee on the Rights of the Child.

**Currency:** developing capabilities, age-sensitive agency, future opportunity and a child's right to participate.

**Designed thesis:** evaluate AI against children's changing capacities and interests, giving children meaningful voice instead of treating adult consent or adult performance as sufficient.

**Mechanism hypothesis:** differentiated testing and child-sensitive feedback may expose harmful assumptions in design and remedy processes. Objection: protection can become surveillance, paternalism and unequal exclusion from useful tools; age verification may itself burden privacy.

**Concession:** keep benefits and expression rights in the comparison; no blanket ban or universal age threshold follows.

**Update rule:** revise restrictions when age/context-specific evidence and children's participation show improved agency or harmful exclusion. Designed commitments remain separate from documented guidance.

**Invisible issue:** authority and competence change across development; neither parents nor providers can simply stand in for the child. Humanists centers judgment and relationships, but lacks age-sensitive rights and participation; Safety Community centers controllability, not children's evolving agency. Builders/Disruptors can widen opportunities while defaulting to adult autonomy. Power Critics/Truth Defenders provide challenge and evidence but not child-friendly procedure. Displaced's formation concerns workers; Environmental Critics and Geopolitical Hawks constrain future burdens without giving present children a central vote.

### Source cards

**missed-children-P001.** UNICEF Innocenti. (2025, December). _Guidance on AI and children: Version 3.0_. https://www.unicef.org/innocenti/reports/policy-guidance-ai-children

**Read scope:** original landing-page highlights, ten requirements, development/method and publication metadata, lines 18–66; full PDF not read.

**Paraphrase:** requirements include child development/well-being, inclusion, privacy and preparation; revision addresses companions and other changing uses. UNICEF describes expert consultation, review and child/caregiver research as inputs. Normative guidance, not a causal developmental study. Institutional child-rights mandate; underlying study methods unassessed. Version/date verified; explicitly supersedes earlier guidance. No correction notice observed in inspected page.

**missed-children-P002.** 5Rights Foundation. (2025). _Children & AI design code_. https://5rightsfoundation.com/wp-content/uploads/2025/03/5rights\_AI\_CODE\_DIGITAL.pdf

**Read scope:** extracted PDF sections 2.1–2.6, PDF pages 7–9 (printed pages 14–19), especially stakeholder engagement and capacities.

**Paraphrase:** the code includes systems indirectly affecting children, calls for consultation that avoids adult assumptions, and distinguishes developmental stages when designing complaints and assessing risks. Advocacy design protocol, not established law or a validated intervention. 5Rights promotes this approach; funding/conflicts not comprehensively checked. Title/source verified; 2025 follows origin hosting context, precise publication day unverified. No correction notice observed in inspected sections. Full 51-page PDF not read.

**missed-children-A001.** Committee on the Rights of the Child. (2021, March 2). _General comment No. 25 (2021) on children's rights in relation to the digital environment_ (CRC/C/GC/25). https://docstore.ohchr.org/SelfServices/FilesHandler.ashx?enc=c9TQhCp7%2B6CcM3F%2ByKxn9YIWeR0nnUKR1L14braoGqGNiCeO4E%2FjsA0LJ6RmAQwVdkbC1oxGlY0H8%2Bv075zAag%3D%3D

**Read scope:** official English extracted text, paragraphs 1–5, 12, 16–21 and 43–44.

**Paraphrase:** digital participation has opportunities and risks; States should hear children's views, respect evolving capacities and provide accessible child-friendly remedies. Consultation included 709 children across 28 countries; not a representative population sample or AI outcome trial. Official treaty interpretation, not a new universal domestic AI statute. Institutional normative role; no financial conflict stated in inspected text. Document symbol/date verified. No correction notice observed; later interpretations not searched comprehensively.

**Stakeholder disagreements to test:** adolescent privacy versus caregiver monitoring; protection versus participation; tailored assistance versus assessment surveillance; children's views versus organizational proxy claims. Sources establish principles, not each side's distribution or strength.

**Michael interview:** (1) What age and institutional context should this lens cover? (2) When should adolescents override parental preferences? (3) What evidence would justify blocking a useful tool? (4) How should children influence design without risky exposure or tracking? (5) Does adding age-specific duties to Humanists preserve this lens's decision power?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/first-four-candidates/disability-self-determination.md

Before SHA-256: cb1cf7af8a80ae1dc977f27d85f5757a69315385747d589b7d8046f3035ddd6e

After SHA-256: b4fb982bad5ca8fafb1e73e42d2242e3e93150869464b08e020b82471780db70

### Before

~~~~markdown
# Disability Self Determination

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

People/interests: disabled people with heterogeneous sensory, mobility, cognitive and psychosocial needs. Inputs: disability-led AAPD, Ariana Aboulafia/Henry Claypool's coauthored analysis and DOJ. Distinct question: who defines a valid performance standard or necessary accommodation? Currency: chosen assistance, independent living, self-description. Difference: Builders' access does not establish accommodation; Humanists' effort-preservation can undervalue assistive tools; aggregate accuracy may hide disability-specific sorting. Sources: [AAPD comments](https://www.aapd.com/wp-content/uploads/2024/02/OMB-AI-Memo-Comments.pdf), [CDT/AAPD report](https://cdt.org/wp-content/uploads/2025/03/2025-03-11-CDT-Building-A-Disability-Inclusive-AI-Ecosystem-report-final.pdf), [DOJ guidance](https://www.ada.gov/resources/ai-guidance/). IDs missed-disability-P001/P002/A001; partial sections and historical official guidance. Shared AAPD source is not independent corroboration. Challenge: no single disability preference or universally suitable tool. Accessible non-AI choices and individual accommodations must remain meaningful.

## Source cards and design reasoning

Constituencies: people with different sensory, mobility, cognitive and psychosocial disabilities across employment, benefits, education and daily life; not interchangeable needs. Direct inputs: disability-led AAPD and named coauthors Henry Claypool/Ariana Aboulafia through AAPD/CDT; independent official example: US Department of Justice.

Currency: independent living, accommodation, self-description and authority over assistance. Designed thesis: disabled people should shape the standards against which AI judges or assists them; preserve chosen assistance while rejecting systems that mistake disability for inability. Mechanism hypothesis: disabled design expertise, individualized accommodations and accessible alternative routes can change errors hidden by aggregate accuracy. Objection: heterogeneous needs can make a single lens misleading; some assistance increases dependence on vendors or caregivers. Concession: explicitly permit conflicting preferences and measure alternatives; assistance is not inherently loss of human agency. Update rule: change deployment when particular impairment/context groups lose access or choice, even if average outcomes improve; support deployment when those groups show chosen capability gains.

Invisible issue: a normative model of speech, behavior or performance can wrongly define qualification before anyone can appeal. Builders' affordable expertise is not accommodation; Displaced represents workers' bargaining, not disability-specific measurement; Humanists' independent effort can wrongly devalue assistive tools. Power Critics supplies rights without centering disabled expertise in choosing the measurement target. Safety/Truth constrain reliability and proof; Disruptors supplies exit but may rely on inaccessible alternatives. Environmental/Geopolitical constraints matter but do not center independent living.

### Source cards

**missed-disability-P001.** American Association of People with Disabilities. (2023, December 5). _Comments on advancing governance, innovation, and risk management for agency use of artificial intelligence_. https://www.aapd.com/wp-content/uploads/2024/02/OMB-AI-Memo-Comments.pdf

Read scope: original PDF opening and search-returned paragraph beginning “With this goal in mind,” addressing agency expertise and accessibility; partial text, not all six pages. Paraphrase: AAPD asks agencies to hire or engage disabled expertise and treat accessibility as a prerequisite rather than an afterthought to governance/bias work. Direct constituency advocacy; no efficacy study. Organization states disability-led cross-disability mission; partner/funder audit absent. Date/title/source verified. Initial PDF opened; later line-positioned retry errored. No correction notice observed in available sections.

**missed-disability-P002.** Aboulafia, A., & Claypool, H. (2025, March). _Building a disability-inclusive AI ecosystem: A cross-disability, cross-systems analysis of best practices_. Center for Democracy & Technology & American Association of People with Disabilities. https://cdt.org/wp-content/uploads/2025/03/2025-03-11-CDT-Building-A-Disability-Inclusive-AI-Ecosystem-report-final.pdf

Read scope: publisher's March 11, 2025 description and PDF title, acknowledgements, contents and introduction (PDF pages 0–5); healthcare recommendation excerpt returned from AAPD-hosted indexed PDF. Paraphrase: the report addresses disabled people's different interactions with employment, education, benefits, ICT, healthcare, transport and criminal justice, offering recommendations for community members, agencies and practitioners. Direct attributed policy analysis, not independent replication or population outcome study. Claypool/AAPD overlaps P001; CDT is a collaborator, so two attributable inputs are not two independent confirmations. Title/authors/date verified. No correction notice seen in scoped text; full 50-page report not read. AAPD-hosted open failed; CDT-hosted copy succeeded.

**missed-disability-A001.** U.S. Department of Justice. (2022, May 12). _Algorithms, artificial intelligence, and disability discrimination in hiring_. https://www.ada.gov/resources/ai-guidance/

Read scope: official guidance sections on protections, screening out and accommodations, web lines 52–112. Paraphrase: a tool usable by blind applicants may still discriminate against people with other disabilities; technology should test job skills rather than unrelated sensory/manual/speech characteristics. Supports mechanism plausibility and an official rights framework; not prevalence estimates or a case-specific legal opinion. Institutional enforcement remit; no financial conflict stated. Title/date/origin verified. No revision notice seen in scoped text; current law/regulatory completeness not claimed.

Stakeholder disagreements to test: individual assistance versus institutional surveillance; self-description versus diagnostic labels; cross-disability advocacy versus group-specific needs; privacy versus collection required to detect disparities. Proposed tensions, not invented interview findings.

Michael interview: (1) Which disabled constituencies need distinct representation? (2) When is assistance autonomy-enhancing despite dependence on a tool? (3) Who defines a valid performance or qualification metric? (4) What alternative must remain available when an AI interface fails? (5) Which disagreement with Builders or Humanists would make this lens indispensable?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Disability Self Determination

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**People/interests:** disabled people with heterogeneous sensory, mobility, cognitive and psychosocial needs. Inputs: disability-led AAPD, Ariana Aboulafia/Henry Claypool's coauthored analysis and DOJ.

**Distinct question:** who defines a valid performance standard or necessary accommodation?

**Currency:** chosen assistance, independent living, self-description. Difference: Builders' access does not establish accommodation; Humanists' effort-preservation can undervalue assistive tools; aggregate accuracy may hide disability-specific sorting.

**Sources:** [AAPD comments](https://www.aapd.com/wp-content/uploads/2024/02/OMB-AI-Memo-Comments.pdf), [CDT/AAPD report](https://cdt.org/wp-content/uploads/2025/03/2025-03-11-CDT-Building-A-Disability-Inclusive-AI-Ecosystem-report-final.pdf), [DOJ guidance](https://www.ada.gov/resources/ai-guidance/). IDs missed-disability-P001/P002/A001; partial sections and historical official guidance. Shared AAPD source is not independent corroboration.

**Challenge:** no single disability preference or universally suitable tool. Accessible non-AI choices and individual accommodations must remain meaningful.

## Source cards and design reasoning

**Constituencies:** people with different sensory, mobility, cognitive and psychosocial disabilities across employment, benefits, education and daily life; not interchangeable needs.

**Direct inputs:** disability-led AAPD and named coauthors Henry Claypool/Ariana Aboulafia through AAPD/CDT; independent official example: US Department of Justice.

**Currency:** independent living, accommodation, self-description and authority over assistance.

**Designed thesis:** disabled people should shape the standards against which AI judges or assists them; preserve chosen assistance while rejecting systems that mistake disability for inability.

**Mechanism hypothesis:** disabled design expertise, individualized accommodations and accessible alternative routes can change errors hidden by aggregate accuracy. Objection: heterogeneous needs can make a single lens misleading; some assistance increases dependence on vendors or caregivers.

**Concession:** explicitly permit conflicting preferences and measure alternatives; assistance is not inherently loss of human agency.

**Update rule:** change deployment when particular impairment/context groups lose access or choice, even if average outcomes improve; support deployment when those groups show chosen capability gains.

**Invisible issue:** a normative model of speech, behavior or performance can wrongly define qualification before anyone can appeal. Builders' affordable expertise is not accommodation; Displaced represents workers' bargaining, not disability-specific measurement; Humanists' independent effort can wrongly devalue assistive tools. Power Critics supplies rights without centering disabled expertise in choosing the measurement target. Safety/Truth constrain reliability and proof; Disruptors supplies exit but may rely on inaccessible alternatives. Environmental/Geopolitical constraints matter but do not center independent living.

### Source cards

**missed-disability-P001.** American Association of People with Disabilities. (2023, December 5). _Comments on advancing governance, innovation, and risk management for agency use of artificial intelligence_. https://www.aapd.com/wp-content/uploads/2024/02/OMB-AI-Memo-Comments.pdf

**Read scope:** original PDF opening and search-returned paragraph beginning “With this goal in mind,” addressing agency expertise and accessibility; partial text, not all six pages.

**Paraphrase:** AAPD asks agencies to hire or engage disabled expertise and treat accessibility as a prerequisite rather than an afterthought to governance/bias work. Direct constituency advocacy; no efficacy study. Organization states disability-led cross-disability mission; partner/funder audit absent. Date/title/source verified. Initial PDF opened; later line-positioned retry errored. No correction notice observed in available sections.

**missed-disability-P002.** Aboulafia, A., & Claypool, H. (2025, March). _Building a disability-inclusive AI ecosystem: A cross-disability, cross-systems analysis of best practices_. Center for Democracy & Technology & American Association of People with Disabilities. https://cdt.org/wp-content/uploads/2025/03/2025-03-11-CDT-Building-A-Disability-Inclusive-AI-Ecosystem-report-final.pdf

**Read scope:** publisher's March 11, 2025 description and PDF title, acknowledgements, contents and introduction (PDF pages 0–5); healthcare recommendation excerpt returned from AAPD-hosted indexed PDF.

**Paraphrase:** the report addresses disabled people's different interactions with employment, education, benefits, ICT, healthcare, transport and criminal justice, offering recommendations for community members, agencies and practitioners. Direct attributed policy analysis, not independent replication or population outcome study. Claypool/AAPD overlaps P001; CDT is a collaborator, so two attributable inputs are not two independent confirmations. Title/authors/date verified. No correction notice seen in scoped text; full 50-page report not read. AAPD-hosted open failed; CDT-hosted copy succeeded.

**missed-disability-A001.** U.S. Department of Justice. (2022, May 12). _Algorithms, artificial intelligence, and disability discrimination in hiring_. https://www.ada.gov/resources/ai-guidance/

**Read scope:** official guidance sections on protections, screening out and accommodations, web lines 52–112.

**Paraphrase:** a tool usable by blind applicants may still discriminate against people with other disabilities; technology should test job skills rather than unrelated sensory/manual/speech characteristics. Supports mechanism plausibility and an official rights framework; not prevalence estimates or a case-specific legal opinion. Institutional enforcement remit; no financial conflict stated. Title/date/origin verified. No revision notice seen in scoped text; current law/regulatory completeness not claimed.

**Stakeholder disagreements to test:** individual assistance versus institutional surveillance; self-description versus diagnostic labels; cross-disability advocacy versus group-specific needs; privacy versus collection required to detect disparities. Proposed tensions, not invented interview findings.

**Michael interview:** (1) Which disabled constituencies need distinct representation? (2) When is assistance autonomy-enhancing despite dependence on a tool? (3) Who defines a valid performance or qualification metric? (4) What alternative must remain available when an AI interface fails? (5) Which disagreement with Builders or Humanists would make this lens indispensable?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/first-four-candidates/indigenous-knowledge-stewards.md

Before SHA-256: 80ed336cd5fdc8a825256cf4e32fa1880e1b129c6b66028400fa03a1db55609b

After SHA-256: 08cfce03a3c3c82f913d1874354a733edd3dedf66dedee6771590d4033681c24

### Before

~~~~markdown
# Indigenous Knowledge Stewards

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

People/interests: particular Indigenous nations, language communities and knowledge keepers. Named inputs include Hēmi Whaanga, Caroline Running Wolf, Noelani Arista, Stephanie Russo Carroll and Maui Hudson, plus Local Contexts. Distinct question: who authorizes community knowledge becoming training data or computational categories? Currency: collective cultural authority, reciprocity, continuity. Difference from nine: state sovereignty and general accountability do not establish collective authority over input reuse. Openness can conflict with context-bound knowledge circulation. Sources: [Indigenous Protocol/AI project](https://www.indigenous-ai.net/position-paper/), [Local Contexts](https://localcontexts.org/), [CARE principles](https://doi.org/10.5334/dsj-2020-043). Source IDs missed-indigenous-P001/P002/A001; contribution descriptions/framework read, not full position paper. Challenge: collective authority may conflict with internal dissent and individual expression. Michael should choose which communities, representative authority and contestation rules this lens may model.

## Source cards and design reasoning

Constituencies: particular Indigenous nations, knowledge keepers and language communities; no universal Indigenous spokesperson. Direct inputs: Indigenous Protocol and AI Working Group contributors, including Jason Edward Lewis, Hēmi Whaanga, Caroline Running Wolf and Noelani Arista; Local Contexts; Stephanie Russo Carroll and Maui Hudson's coauthored CARE framework. Attribution is limited to supplied source descriptions and inspected sections, not reconstructed personal beliefs.

Currency: collective authority over knowledge, reciprocal obligations, cultural/language continuity. Designed thesis: an AI system's usefulness or openness does not authorize appropriation of community knowledge; originating communities should shape purposes, permissions and computational representations. Mechanism hypothesis: collective governance and culturally grounded design can change what gets collected, shared and modeled before downstream appeals become necessary. Strongest objection: collective restrictions can conflict with individual members' expression, scientific reuse and open commons, while disputed representatives might exclude dissent. Concession: authority must be specific and internally contestable; neither all data closure nor a single cultural ontology is warranted. Update rule: revise permissions/design when community-defined benefits fail, representation is challenged, or verified community agreement supports another route. These policy commitments are designed extensions, not endorsements.

Invisible issue: who may decide whether knowledge should become a model input at all, and whether the model's categories respect its knowledge system. Power Critics can contest domination; Environmental Critics can protect territory; neither centers collective cultural authority over reuse. Geopolitical Hawks' state sovereignty is not Indigenous authority within states. Disruptors' openness can directly conflict with context-bound circulation; Humanists' meaning does not specify collective data protocols. Builders can fund language tools without transferring design authority. Displaced, Truth Defenders and Safety Community supply relevant livelihood, provenance and control constraints but cannot substitute for knowledge keepers' authority.

### Source cards

**missed-indigenous-P001.** Indigenous Protocol and Artificial Intelligence Working Group. (2020). _Indigenous protocol and artificial intelligence position paper_ \[Publisher's contribution descriptions]. https://www.indigenous-ai.net/position-paper/

Read scope: original project HTML overview and named contribution descriptions, especially “AI: a new (r)evolution or the new colonizer,” “Indigenous Protocols and Artificial Intelligence in Action,” and “Indigenizing AI,” web lines 171–174 and 221–232. Paraphrase: Whaanga's contribution addresses extraction and displacement of Indigenous understandings; Running Wolf and Arista's prototype account integrates customary knowledge holders and language keepers from the start and questions existing non-Indigenous language modules. Supports distinctive design authority, not an empirical estimate of AI harm. Project advocacy/research interest; funding not audited. Existence and named attribution verified on origin page; full 205-page paper not read. Date 2020 is project publication context, not an independently verified day. No correction notice observed in inspected descriptions; no registry-wide check.

**missed-indigenous-P002.** Local Contexts. (n.d.). _Grounding Indigenous rights_. Retrieved October 14, 2026, from https://localcontexts.org/

Read scope: “What is Local Contexts?”, labels/notices, and community accounts, web lines 5–49. Paraphrase: community-controlled Traditional Knowledge and Biocultural labels attach cultural authority, provenance, protocols and circulation permissions to collections/data; institutions use notices to acknowledge interests. Supports an existing governance mechanism, not proof labels legally prohibit all model training or ensure enforcement. Organization promotes its own tools; operational/funder audit absent. Origin page identity verified; page undated and mutable. No correction notice seen in scoped text. Later event listings excluded from factual claims.

**missed-indigenous-A001.** Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovett, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. _Data Science Journal, 19_, Article 43. https://doi.org/10.5334/dsj-2020-043

Read scope: abstract, introduction, background, rationale/development, supporting concepts, conclusion and acknowledgements on publisher HTML. Paraphrase: CARE complements FAIR's reuse orientation with collective benefit, authority to control, responsibility and ethics; community governance includes collection through reuse. Peer-reviewed practice/framework paper, not causal evaluation; authors developed the principles, so this is academic support but not independent validation of their efficacy. Publisher identifies Parsons as editor-in-chief with no role in review/editing. DOI, authors, journal, article number and November 4, 2020 publication verified. No correction/retraction banner observed; Crossmark/registry search not performed.

Stakeholder disagreements to test: community versus individual authorization; language revitalization versus restricted circulation; open science versus purpose-bound reuse; who represents displaced/diaspora members. These are interview hypotheses, not observed consensus.

Michael interview: (1) Which specific community and authority could this lens legitimately model? (2) When should an individual member's consent be insufficient for collective knowledge? (3) How should internal dissent contest community permissions? (4) What language/design benefit would justify approved reuse? (5) Would you absorb this into Power Critics, and what central commitment would change?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Indigenous Knowledge Stewards

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**People/interests:** particular Indigenous nations, language communities and knowledge keepers. Named inputs include Hēmi Whaanga, Caroline Running Wolf, Noelani Arista, Stephanie Russo Carroll and Maui Hudson, plus Local Contexts.

**Distinct question:** who authorizes community knowledge becoming training data or computational categories?

**Currency:** collective cultural authority, reciprocity, continuity.

**Difference from nine:** state sovereignty and general accountability do not establish collective authority over input reuse. Openness can conflict with context-bound knowledge circulation.

**Sources:** [Indigenous Protocol/AI project](https://www.indigenous-ai.net/position-paper/), [Local Contexts](https://localcontexts.org/), [CARE principles](https://doi.org/10.5334/dsj-2020-043). Source IDs missed-indigenous-P001/P002/A001; contribution descriptions/framework read, not full position paper.

**Challenge:** collective authority may conflict with internal dissent and individual expression. Michael should choose which communities, representative authority and contestation rules this lens may model.

## Source cards and design reasoning

**Constituencies:** particular Indigenous nations, knowledge keepers and language communities; no universal Indigenous spokesperson.

**Direct inputs:** Indigenous Protocol and AI Working Group contributors, including Jason Edward Lewis, Hēmi Whaanga, Caroline Running Wolf and Noelani Arista; Local Contexts; Stephanie Russo Carroll and Maui Hudson's coauthored CARE framework. Attribution is limited to supplied source descriptions and inspected sections, not reconstructed personal beliefs.

**Currency:** collective authority over knowledge, reciprocal obligations, cultural/language continuity.

**Designed thesis:** an AI system's usefulness or openness does not authorize appropriation of community knowledge; originating communities should shape purposes, permissions and computational representations.

**Mechanism hypothesis:** collective governance and culturally grounded design can change what gets collected, shared and modeled before downstream appeals become necessary.

**Strongest objection:** collective restrictions can conflict with individual members' expression, scientific reuse and open commons, while disputed representatives might exclude dissent.

**Concession:** authority must be specific and internally contestable; neither all data closure nor a single cultural ontology is warranted.

**Update rule:** revise permissions/design when community-defined benefits fail, representation is challenged, or verified community agreement supports another route. These policy commitments are designed extensions, not endorsements.

**Invisible issue:** who may decide whether knowledge should become a model input at all, and whether the model's categories respect its knowledge system. Power Critics can contest domination; Environmental Critics can protect territory; neither centers collective cultural authority over reuse. Geopolitical Hawks' state sovereignty is not Indigenous authority within states. Disruptors' openness can directly conflict with context-bound circulation; Humanists' meaning does not specify collective data protocols. Builders can fund language tools without transferring design authority. Displaced, Truth Defenders and Safety Community supply relevant livelihood, provenance and control constraints but cannot substitute for knowledge keepers' authority.

### Source cards

**missed-indigenous-P001.** Indigenous Protocol and Artificial Intelligence Working Group. (2020). _Indigenous protocol and artificial intelligence position paper_ \[Publisher's contribution descriptions]. https://www.indigenous-ai.net/position-paper/

**Read scope:** original project HTML overview and named contribution descriptions, especially “AI: a new (r)evolution or the new colonizer,” “Indigenous Protocols and Artificial Intelligence in Action,” and “Indigenizing AI,” web lines 171–174 and 221–232.

**Paraphrase:** Whaanga's contribution addresses extraction and displacement of Indigenous understandings; Running Wolf and Arista's prototype account integrates customary knowledge holders and language keepers from the start and questions existing non-Indigenous language modules. Supports distinctive design authority, not an empirical estimate of AI harm. Project advocacy/research interest; funding not audited. Existence and named attribution verified on origin page; full 205-page paper not read. Date 2020 is project publication context, not an independently verified day. No correction notice observed in inspected descriptions; no registry-wide check.

**missed-indigenous-P002.** Local Contexts. (n.d.). _Grounding Indigenous rights_. Retrieved October 14, 2026, from https://localcontexts.org/

**Read scope:** “What is Local Contexts?”, labels/notices, and community accounts, web lines 5–49.

**Paraphrase:** community-controlled Traditional Knowledge and Biocultural labels attach cultural authority, provenance, protocols and circulation permissions to collections/data; institutions use notices to acknowledge interests. Supports an existing governance mechanism, not proof labels legally prohibit all model training or ensure enforcement. Organization promotes its own tools; operational/funder audit absent. Origin page identity verified; page undated and mutable. No correction notice seen in scoped text. Later event listings excluded from factual claims.

**missed-indigenous-A001.** Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovett, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. _Data Science Journal, 19_, Article 43. https://doi.org/10.5334/dsj-2020-043

**Read scope:** abstract, introduction, background, rationale/development, supporting concepts, conclusion and acknowledgements on publisher HTML.

**Paraphrase:** CARE complements FAIR's reuse orientation with collective benefit, authority to control, responsibility and ethics; community governance includes collection through reuse. Peer-reviewed practice/framework paper, not causal evaluation; authors developed the principles, so this is academic support but not independent validation of their efficacy. Publisher identifies Parsons as editor-in-chief with no role in review/editing. DOI, authors, journal, article number and November 4, 2020 publication verified. No correction/retraction banner observed; Crossmark/registry search not performed.

**Stakeholder disagreements to test:** community versus individual authorization; language revitalization versus restricted circulation; open science versus purpose-bound reuse; who represents displaced/diaspora members. These are interview hypotheses, not observed consensus.

**Michael interview:** (1) Which specific community and authority could this lens legitimately model? (2) When should an individual member's consent be insufficient for collective knowledge? (3) How should internal dissent contest community permissions? (4) What language/design benefit would justify approved reuse? (5) Would you absorb this into Power Critics, and what central commitment would change?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/first-four-candidates/patients-and-treatment-sovereignty.md

Before SHA-256: 1c05f9c70b97d764cb296c22a8046933e3dcdbd180f6c6f5ea502df125f40f73

After SHA-256: f40eb0e29c19ab5fe7e412cca489f8cc3fdf10701db683c6d733b9d7349467fc

### Before

~~~~markdown
# Patients And Treatment Sovereignty

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

People/interests: patients, including chronic/rare-condition patients and carers; patient organizations and clinicians are imperfect proxies. Inputs: European Patients' Forum, Patients Association and WHO. Distinct question: what counts as treatment success to the person bearing its consequences? Currency: patient-defined outcomes, bodily integrity, meaningful clinical choice. Difference: safety, access and professional oversight already matter in nine; they do not necessarily give patients authority over treatment goals or a viable refusal path. This is partly covered and potentially absorbable into existing cards. Sources: [European Patients' Forum position](https://www.eu-patient.eu/globalassets/policy/epf-position-paper-on-ai-in-healthcare.pdf), [Patients Association response](https://www.patients-association.org.uk/blog/patients-association-response-to-the-mhras-call-for-evidence-on-ai-regulation), [WHO guidance](https://www.who.int/publications/i/item/9789240029200). IDs missed-patients-P001/P002/A001; position/summary/guidance, not clinical effectiveness studies. Challenge: token participation, unrepresentative advocates and costly delays. No absolute veto over emergency care/population research or clinical advice. “Patient-defined care” is a possible clearer name for Michael to assess.

## Source cards and design reasoning

Constituencies: patients, including people with chronic/rare conditions and carers; clinicians, purchasers and patient organizations are not perfect proxies. Direct inputs: European Patients' Forum and UK's Patients Association; independent official support: WHO.

Currency: personally meaningful health outcomes, bodily integrity, informed treatment choice and continuity of care. Designed thesis: clinical AI should be evaluated against patients' goals and usable choices, rather than institutional efficiency or a professional's retained control alone. Mechanism hypothesis: patients' experiential knowledge can alter which outcomes a system optimizes; explanation, co-design and a viable human care path may make refusal meaningful. Objection: patient involvement can be tokenistic and organizations can favor highly engaged members; promising treatment might be delayed or unfairly withheld by expensive participation requirements. Concession: compare health access benefits, including waiting-time costs, and do not grant every patient a veto over population research or emergency care. Update rule: modify claims/deployment when clinical outcomes, subgroup harms or patient-defined goals diverge; support validated uses with actual choice and better care. These are designed commitments, not patient consensus or medical advice.

Invisible issue: what treatment success means to the person living its tradeoffs; professional supervision does not alone establish patient authority. Safety Community covers controllability without treatment preferences; Humanists protects relationships without clinical consent and outcome choice; Builders measures access without necessarily measuring personally chosen health goals. Power Critics can provide appeals, Truth Defenders evidence, Displaced clinical worker formation, and Disruptors alternatives, but each can leave patients downstream of institutional decisions. Environmental/Geopolitical priorities can allocate resources while overlooking individual health tradeoffs.

### Source cards

**missed-patients-P001.** European Patients' Forum. (2023, October). _Artificial intelligence in healthcare: Advancing patient-centric care through co-design and responsible implementation_. https://www.eu-patient.eu/globalassets/policy/epf-position-paper-on-ai-in-healthcare.pdf

Read scope: PDF introduction, concerns and recommendations on patient engagement/human control (PDF pages 1–5 and 7–8). Paraphrase: EPF grounds recommendations in member/advocate consultation, seeking patient engagement, transparency, privacy, human autonomy and co-design; patient communities contribute condition-specific knowledge. This establishes organizational priorities, not representative patient agreement or AI's clinical efficacy. Advocacy constituency interests; funding not fully audited. October 2023 verified in document despite misleading later search publication label. Historical references to proposed legislation do not establish 2026 law. No correction notice observed in read sections.

**missed-patients-P002.** The Patients Association. (2026, February 10; updated February 16). _The Patients Association response to the MHRA's call for evidence on AI regulation_. https://www.patients-association.org.uk/blog/patients-association-response-to-the-mhras-call-for-evidence-on-ai-regulation

Read scope: original HTML report summary/method, web lines 25–52; underlying report, questionnaire and dataset not downloaded. Paraphrase: 243 survey respondents informed a consultation response seeking transparency, stricter regulation and privacy assurances. These respondents are a bounded snapshot, not all NHS patients. Page discloses a charitable EBO.AI grant and states funder had no influence on design/delivery; treat that as a disclosure claim, not independently audited independence. Origin/title/publication/update verified. No further correction notice observed; updated page used.

**missed-patients-A001.** World Health Organization. (2021, June 28). _Ethics and governance of artificial intelligence for health_. https://www.who.int/publications/i/item/9789240029200

Read scope: original publication overview/metadata, web lines 79–110; full 150-page report not read. Paraphrase: expert-deliberated guidance places ethics/human rights in design and use and seeks accountability/responsiveness to people whose health is affected. Official normative support, not empirical treatment-effect evidence. Institutional public-health remit; underlying experts' individual interests not audited. Title/date/WHO authorship/ISBN 9789240029200 verified. No correction notice seen on landing page; subsequent guidance not comprehensively checked.

Stakeholder disagreements to test: urgent access versus explanation/validation; patient goals versus institutional outcome metrics; carer/clinician protection versus patient refusal; data reuse versus privacy; patients' organizations versus less organized patients. Not fabricated group positions.

Michael interview: (1) What patient goal could conflict with a system's clinical metric? (2) When must refusing AI preserve equivalent human care? (3) How should urgent access weigh against uncertain validation? (4) Who represents patients who cannot participate in co-design? (5) Could Safety plus Humanists cover this without adding patients' own treatment authority?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Patients And Treatment Sovereignty

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**People/interests:** patients, including chronic/rare-condition patients and carers; patient organizations and clinicians are imperfect proxies. Inputs: European Patients' Forum, Patients Association and WHO.

**Distinct question:** what counts as treatment success to the person bearing its consequences?

**Currency:** patient-defined outcomes, bodily integrity, meaningful clinical choice. Difference: safety, access and professional oversight already matter in nine; they do not necessarily give patients authority over treatment goals or a viable refusal path. This is partly covered and potentially absorbable into existing cards.

**Sources:** [European Patients' Forum position](https://www.eu-patient.eu/globalassets/policy/epf-position-paper-on-ai-in-healthcare.pdf), [Patients Association response](https://www.patients-association.org.uk/blog/patients-association-response-to-the-mhras-call-for-evidence-on-ai-regulation), [WHO guidance](https://www.who.int/publications/i/item/9789240029200). IDs missed-patients-P001/P002/A001; position/summary/guidance, not clinical effectiveness studies.

**Challenge:** token participation, unrepresentative advocates and costly delays. No absolute veto over emergency care/population research or clinical advice. “Patient-defined care” is a possible clearer name for Michael to assess.

## Source cards and design reasoning

**Constituencies:** patients, including people with chronic/rare conditions and carers; clinicians, purchasers and patient organizations are not perfect proxies.

**Direct inputs:** European Patients' Forum and UK's Patients Association; independent official support: WHO.

**Currency:** personally meaningful health outcomes, bodily integrity, informed treatment choice and continuity of care.

**Designed thesis:** clinical AI should be evaluated against patients' goals and usable choices, rather than institutional efficiency or a professional's retained control alone.

**Mechanism hypothesis:** patients' experiential knowledge can alter which outcomes a system optimizes; explanation, co-design and a viable human care path may make refusal meaningful. Objection: patient involvement can be tokenistic and organizations can favor highly engaged members; promising treatment might be delayed or unfairly withheld by expensive participation requirements.

**Concession:** compare health access benefits, including waiting-time costs, and do not grant every patient a veto over population research or emergency care.

**Update rule:** modify claims/deployment when clinical outcomes, subgroup harms or patient-defined goals diverge; support validated uses with actual choice and better care. These are designed commitments, not patient consensus or medical advice.

**Invisible issue:** what treatment success means to the person living its tradeoffs; professional supervision does not alone establish patient authority. Safety Community covers controllability without treatment preferences; Humanists protects relationships without clinical consent and outcome choice; Builders measures access without necessarily measuring personally chosen health goals. Power Critics can provide appeals, Truth Defenders evidence, Displaced clinical worker formation, and Disruptors alternatives, but each can leave patients downstream of institutional decisions. Environmental/Geopolitical priorities can allocate resources while overlooking individual health tradeoffs.

### Source cards

**missed-patients-P001.** European Patients' Forum. (2023, October). _Artificial intelligence in healthcare: Advancing patient-centric care through co-design and responsible implementation_. https://www.eu-patient.eu/globalassets/policy/epf-position-paper-on-ai-in-healthcare.pdf

**Read scope:** PDF introduction, concerns and recommendations on patient engagement/human control (PDF pages 1–5 and 7–8).

**Paraphrase:** EPF grounds recommendations in member/advocate consultation, seeking patient engagement, transparency, privacy, human autonomy and co-design; patient communities contribute condition-specific knowledge. This establishes organizational priorities, not representative patient agreement or AI's clinical efficacy. Advocacy constituency interests; funding not fully audited. October 2023 verified in document despite misleading later search publication label. Historical references to proposed legislation do not establish 2026 law. No correction notice observed in read sections.

**missed-patients-P002.** The Patients Association. (2026, February 10; updated February 16). _The Patients Association response to the MHRA's call for evidence on AI regulation_. https://www.patients-association.org.uk/blog/patients-association-response-to-the-mhras-call-for-evidence-on-ai-regulation

**Read scope:** original HTML report summary/method, web lines 25–52; underlying report, questionnaire and dataset not downloaded.

**Paraphrase:** 243 survey respondents informed a consultation response seeking transparency, stricter regulation and privacy assurances. These respondents are a bounded snapshot, not all NHS patients. Page discloses a charitable EBO.AI grant and states funder had no influence on design/delivery; treat that as a disclosure claim, not independently audited independence. Origin/title/publication/update verified. No further correction notice observed; updated page used.

**missed-patients-A001.** World Health Organization. (2021, June 28). _Ethics and governance of artificial intelligence for health_. https://www.who.int/publications/i/item/9789240029200

**Read scope:** original publication overview/metadata, web lines 79–110; full 150-page report not read.

**Paraphrase:** expert-deliberated guidance places ethics/human rights in design and use and seeks accountability/responsiveness to people whose health is affected. Official normative support, not empirical treatment-effect evidence. Institutional public-health remit; underlying experts' individual interests not audited. Title/date/WHO authorship/ISBN 9789240029200 verified. No correction notice seen on landing page; subsequent guidance not comprehensively checked.

**Stakeholder disagreements to test:** urgent access versus explanation/validation; patient goals versus institutional outcome metrics; carer/clinician protection versus patient refusal; data reuse versus privacy; patients' organizations versus less organized patients. Not fabricated group positions.

**Michael interview:** (1) What patient goal could conflict with a system's clinical metric? (2) When must refusing AI preserve equivalent human care? (3) How should urgent access weigh against uncertain validation? (4) Who represents patients who cannot participate in co-design? (5) Could Safety plus Humanists cover this without adding patients' own treatment authority?

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/missed-lenses-research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/civic-co-authors.md

Before SHA-256: b2d947ca420994631c6be1bdda7dd93db3f100539450bb891d7e61ca4632ed53

After SHA-256: d804e97777c81cb99536c9a674aa7c39294f61ff6b0277003ec7e04ec24907f0

### Before

~~~~markdown
# Civic Co Authors

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Citizens in assemblies and deliberative panels. Distinct question: Who chooses the purposes before systems are procured? Possible absorption: Power Critics. Evidence: more-civic-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-civic-D001.** Constituency: ordinary citizens participating in assemblies/juries; organized evidence through OECD's deliberative-practice research \[more-civic-S001]. Currency: legitimate collective purpose-setting, informed compromise, democratic authorship. Missing question: who chooses what AI should optimize before technical experts or vendors set the agenda? Hypothetical decision: let a representative deliberative panel set acceptable objectives for municipal allocation AI before procurement, rather than merely appeal individual outcomes afterward. Mechanism hypothesis: collective agenda-setting changes the optimization target. Objection: panels can be unrepresentative, slow, advisory or manipulated. Absorption: Power Critics' democratic agency could take this in; distinguish co-authorship from post hoc oversight or exit. This particular AI use is an inference, not evaluated in the source.

**more-civic-S001 — verified official comparative report.** OECD. (2020, June 10). _Innovative citizen participation and new democratic institutions: Catching the deliberative wave_. OECD Publishing. https://doi.org/10.1787/339306da-en

Read: original publication HTML abstract/metadata, lines 3699–3752. Paraphrase: report examines nearly 300 deliberative practices, different designs and tradeoffs, including embedding participation in institutions. Descriptive comparative evidence, not an AI deployment trial or guarantee of representative legitimacy. COI: OECD governance remit and practitioner collaboration; selection bias/unseen methods not fully assessed. Title/date/DOI/organization verified; full 196 pages unread. No correction notice seen in accessed abstract/record.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Civic Co Authors

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Citizens in assemblies and deliberative panels.

**Distinct question:** Who chooses the purposes before systems are procured? Possible absorption: Power Critics. Evidence: more-civic-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-civic-D001.** Constituency: ordinary citizens participating in assemblies/juries; organized evidence through OECD's deliberative-practice research \[more-civic-S001].

**Currency:** legitimate collective purpose-setting, informed compromise, democratic authorship. Missing question: who chooses what AI should optimize before technical experts or vendors set the agenda? Hypothetical decision: let a representative deliberative panel set acceptable objectives for municipal allocation AI before procurement, rather than merely appeal individual outcomes afterward.

**Mechanism hypothesis:** collective agenda-setting changes the optimization target. Objection: panels can be unrepresentative, slow, advisory or manipulated. Absorption: Power Critics' democratic agency could take this in; distinguish co-authorship from post hoc oversight or exit. This particular AI use is an inference, not evaluated in the source.

**more-civic-S001 — verified official comparative report.** OECD. (2020, June 10). _Innovative citizen participation and new democratic institutions: Catching the deliberative wave_. OECD Publishing. https://doi.org/10.1787/339306da-en

Read: original publication HTML abstract/metadata, lines 3699–3752.

**Paraphrase:** report examines nearly 300 deliberative practices, different designs and tradeoffs, including embedding participation in institutions. Descriptive comparative evidence, not an AI deployment trial or guarantee of representative legitimacy. COI: OECD governance remit and practitioner collaboration; selection bias/unseen methods not fully assessed. Title/date/DOI/organization verified; full 196 pages unread. No correction notice seen in accessed abstract/record.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/dependent-adopters.md

Before SHA-256: 52fe938bd2fcd86146daf1c52d37b405d42d92f2d28a85692d374ccec55c5b1e

After SHA-256: 355fa0e5af1cdff839455fb9d0d0e91897b39fd0492ff654166fd4a5c7c8553a

### Before

~~~~markdown
# Dependent Adopters

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Established SMEs purchasing AI. Distinct question: Can purchasers afford integration, support and vendor dependence? Possible absorption: Builders / Disruptors. Evidence: more-adopters-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-adopters-D001.** Constituency: established SMEs buying AI, distinct from frontier builders or disruption-oriented entrants; OECD survey respondents supply bounded empirical input \[more-adopters-S001]. Currency: affordable adaptation, operating continuity, manageable skills/compliance burden. Missing question: can a small existing business maintain this tool after adopting it? Hypothetical decision: choose a modest documented service with training/support over a powerful open model that requires scarce staff expertise. Mechanism hypothesis: complementary training capacity determines usable adoption. Objection: subsidizing incumbents can protect inefficiency or pass employers' training costs to the public. Absorption: Builders may readily absorb capability diffusion; Disruptors already asks whether openness supplies practical agency. Separate lens useful only when purchaser constraints conflict with both deployment enthusiasm and self-hosting freedom.

**more-adopters-S001 — verified official survey report chapter.** OECD. (2025, November 5). _Generative AI and the SME workforce: New survey evidence_ (Chapter 4, “Are SMEs prepared for generative AI?”). OECD Publishing. https://doi.org/10.1787/2d08b99d-en

Read: original chapter at https://www.oecd.org/en/publications/generative-ai-and-the-sme-workforce\_2d08b99d-en/full-report/component-6.html, sections on training, legal research and organizational guidelines, lines 3889–3896 and 3925–3926, metadata 3699–3740. Paraphrase: small firms face training time/resource constraints; guidelines can address undisclosed use and associated concerns. Not causal estimates or all SMEs worldwide. COI: OECD policy remit; survey selection/method not fully read. Title/date/DOI verified. No correction notice in scoped text; report not completely read.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Dependent Adopters

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Established SMEs purchasing AI.

**Distinct question:** Can purchasers afford integration, support and vendor dependence? Possible absorption: Builders / Disruptors. Evidence: more-adopters-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-adopters-D001.** Constituency: established SMEs buying AI, distinct from frontier builders or disruption-oriented entrants; OECD survey respondents supply bounded empirical input \[more-adopters-S001].

**Currency:** affordable adaptation, operating continuity, manageable skills/compliance burden. Missing question: can a small existing business maintain this tool after adopting it? Hypothetical decision: choose a modest documented service with training/support over a powerful open model that requires scarce staff expertise.

**Mechanism hypothesis:** complementary training capacity determines usable adoption. Objection: subsidizing incumbents can protect inefficiency or pass employers' training costs to the public. Absorption: Builders may readily absorb capability diffusion; Disruptors already asks whether openness supplies practical agency. Separate lens useful only when purchaser constraints conflict with both deployment enthusiasm and self-hosting freedom.

**more-adopters-S001 — verified official survey report chapter.** OECD. (2025, November 5). _Generative AI and the SME workforce: New survey evidence_ (Chapter 4, “Are SMEs prepared for generative AI?”). OECD Publishing. https://doi.org/10.1787/2d08b99d-en

Read: original chapter at https://www.oecd.org/en/publications/generative-ai-and-the-sme-workforce\_2d08b99d-en/full-report/component-6.html, sections on training, legal research and organizational guidelines, lines 3889–3896 and 3925–3926, metadata 3699–3740.

**Paraphrase:** small firms face training time/resource constraints; guidelines can address undisclosed use and associated concerns. Not causal estimates or all SMEs worldwide. COI: OECD policy remit; survey selection/method not fully read. Title/date/DOI verified. No correction notice in scoped text; report not completely read.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/development-first-coalitionists.md

Before SHA-256: c665663347cec13bc01a0f3f2ec559bfb4e769f976544fd0d0bf1049987f9e1c

After SHA-256: 52348a7944e1c4b36c58b3c5ad12ddbb9e266a81ff0aedd4e251d3e5c4dec878

### Before

~~~~markdown
# Development First Coalitionists

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Regional institutions and development-oriented states, including AU. Distinct question: Can local development goals outrank frontier strategic rivalry? Possible absorption: Geopolitical Hawks / Builders. Evidence: more-development-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-development-D001.** Institutional inputs: African Union and member-state development interests; not an invented unified African citizen voice \[more-development-S001]. Currency: development bargaining space, regional coordination, capability on locally chosen priorities. Missing question: can countries choose beneficial partnerships without treating frontier dominance as the main goal? Hypothetical decision: prioritize regional agricultural/service infrastructure and compatible cooperation over financing a national prestige frontier model or an exclusive strategic alliance. Mechanism hypothesis: coordinated development needs change investments and bargaining conditions. Objection: regional institutions can subordinate citizens to government ambition and reproduce elite extraction. Absorption: Geopolitical Hawks now includes third-country agency, Builders diffusion. Distinct only if development goals outrank relative strategic dominance. “Nonalignment” is a possible interview question, not an attributed AU stance from this source.

**more-development-S001 — verified original institutional strategy description.** African Union. (2024, August 9). _Continental artificial intelligence strategy_. https://au.int/en/documents/20240809/continental-artificial-intelligence-strategy

Read: original document description, lines 247–260. Paraphrase: AU describes an Africa-centric development focus and regional/global cooperation, with Executive Council endorsement July 18–19, 2024. Official strategic aspirations, not achieved outcomes or continental popular consensus. COI: institutional development/integration agenda; implementation/funders unassessed. Page date/title and endorsement dates verified; full July strategy PDF not read. No correction notice observed in accessed description.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Development First Coalitionists

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Regional institutions and development-oriented states, including AU.

**Distinct question:** Can local development goals outrank frontier strategic rivalry? Possible absorption: Geopolitical Hawks / Builders. Evidence: more-development-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-development-D001.** Institutional inputs: African Union and member-state development interests; not an invented unified African citizen voice \[more-development-S001].

**Currency:** development bargaining space, regional coordination, capability on locally chosen priorities. Missing question: can countries choose beneficial partnerships without treating frontier dominance as the main goal? Hypothetical decision: prioritize regional agricultural/service infrastructure and compatible cooperation over financing a national prestige frontier model or an exclusive strategic alliance.

**Mechanism hypothesis:** coordinated development needs change investments and bargaining conditions. Objection: regional institutions can subordinate citizens to government ambition and reproduce elite extraction. Absorption: Geopolitical Hawks now includes third-country agency, Builders diffusion. Distinct only if development goals outrank relative strategic dominance. “Nonalignment” is a possible interview question, not an attributed AU stance from this source.

**more-development-S001 — verified original institutional strategy description.** African Union. (2024, August 9). _Continental artificial intelligence strategy_. https://au.int/en/documents/20240809/continental-artificial-intelligence-strategy

Read: original document description, lines 247–260.

**Paraphrase:** AU describes an Africa-centric development focus and regional/global cooperation, with Executive Council endorsement July 18–19, 2024. Official strategic aspirations, not achieved outcomes or continental popular consensus. COI: institutional development/integration agenda; implementation/funders unassessed. Page date/title and endorsement dates verified; full July strategy PDF not read. No correction notice observed in accessed description.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/everyday-buyers.md

Before SHA-256: 25448a29ed2fbc52ec4f7587ff3108b385b415b22e29c6a4b1360f9ce9bcda75

After SHA-256: ee806e2e60765800a50c79cb0547b99a3d436c1d1956973e3460e197b4b33fe2

### Before

~~~~markdown
# Everyday Buyers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: European consumer organizations/BEUC. Distinct question: Who provides remedies for ordinary AI product failure? Possible absorption: Power Critics / Builders. Evidence: more-buyers-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-buyers-D001.** Real organized interest: European consumer organizations represented by BEUC; direct input Agustín Reyna \[more-buyers-S001]. Currency: usable product quality, protection when purchases fail, fair terms and practical consumer confidence. Missing question: who remedies ordinary AI product failure, even where no spectacular safety event or structural monopoly exists? Hypothetical decision: require a simple refund/repair route for a misleading AI subscription before supporting market expansion. Mechanism hypothesis: effective remedies alter incentives and make benefits usable. Strongest objection: regulation may impede inexpensive experimentation. Absorption test: Power Critics already centers contestation and Builders user outcomes; a distinct buyer lens earns its place only if mundane product remedies change the decision. Consumer bargaining priorities are designed; source does not endorse this exact refund policy.

**more-buyers-S001 — verified original statement.** Reyna, A. (2025, February 18). _Our takeaway from the AI Action Summit: Consumer protection isn't what is holding Europe back in AI_. BEUC. https://blog.beuc.eu/our-takeaway-from-the-ai-action-summit-consumer-protection-isnt-what-is-holding-europe-back-in-ai/

Read: original HTML “Regulation for progress,” “Building trust,” “Enforce, baby, enforce,” lines 33–71. Paraphrase: Reyna argues consumer protection and enforcement support trustworthy adoption and open competition rather than inherently obstruct innovation. Attributed advocacy, not causal proof or current-law audit. COI: consumer organization advances its constituency's regulatory agenda; funding not audited. Date/byline verified. Correction check: no notice seen in inspected text; no external registry check.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Everyday Buyers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** European consumer organizations/BEUC.

**Distinct question:** Who provides remedies for ordinary AI product failure? Possible absorption: Power Critics / Builders. Evidence: more-buyers-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-buyers-D001.** Real organized interest: European consumer organizations represented by BEUC; direct input Agustín Reyna \[more-buyers-S001].

**Currency:** usable product quality, protection when purchases fail, fair terms and practical consumer confidence. Missing question: who remedies ordinary AI product failure, even where no spectacular safety event or structural monopoly exists? Hypothetical decision: require a simple refund/repair route for a misleading AI subscription before supporting market expansion.

**Mechanism hypothesis:** effective remedies alter incentives and make benefits usable.

**Strongest objection:** regulation may impede inexpensive experimentation. Absorption test: Power Critics already centers contestation and Builders user outcomes; a distinct buyer lens earns its place only if mundane product remedies change the decision. Consumer bargaining priorities are designed; source does not endorse this exact refund policy.

**more-buyers-S001 — verified original statement.** Reyna, A. (2025, February 18). _Our takeaway from the AI Action Summit: Consumer protection isn't what is holding Europe back in AI_. BEUC. https://blog.beuc.eu/our-takeaway-from-the-ai-action-summit-consumer-protection-isnt-what-is-holding-europe-back-in-ai/

Read: original HTML “Regulation for progress,” “Building trust,” “Enforce, baby, enforce,” lines 33–71.

**Paraphrase:** Reyna argues consumer protection and enforcement support trustworthy adoption and open competition rather than inherently obstruct innovation. Attributed advocacy, not causal proof or current-law audit. COI: consumer organization advances its constituency's regulatory agenda; funding not audited. Date/byline verified. Correction check: no notice seen in inspected text; no external registry check.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/language-bridge-builders.md

Before SHA-256: db438be95a80a44b80f56be9234828633db1d86c08f66fd998abd2bab7f9faa1

After SHA-256: 7bdf09b72c8c04657e3419e7fa4665d8de8a055fc72435194e1809a6975e1acb

### Before

~~~~markdown
# Language Bridge Builders

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: African-language researchers, translators and multilingual users. Distinct question: Whose meanings and research authorship survive the language pipeline? Possible absorption: Builders / Humanists; overlap with prior Indigenous candidate. Evidence: more-languages-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-languages-D001.** Constituency: African-language NLP researchers, translators, language-using businesses and wider multilingual users; direct organized input Masakhane \[more-languages-S001]. Currency: semantic fidelity, participation in technological authorship, interoperable multilingual communication. Missing question: whose categories, idioms and names survive translation and whose researchers define evaluation? Hypothetical decision: invest in language-specific evaluation and local researcher leadership before deploying a cheaper English-centered translation model. Mechanism hypothesis: evaluation and research authorship alter what counts as successful language performance. Objection: language-specific investment may fragment resources or produce weak tools with token local ownership. Absorption: Builders can extend access and Humanists protect expression; substantial overlap with prior Indigenous lens requires care. Distinction here is cross-language communication/evaluation and open participatory research, not collective restricted-knowledge permissions. If that distinction does not change decisions, reject rather than relabel Indigenous stewardship.

**more-languages-S001 — verified original community statement.** Masakhane. (n.d.). _Masakhane_. Retrieved October 14, 2026, from https://www.masakhane.io/

Read: “Our Mission,” “Our Values,” and collaboration guidance, lines 14–27 and 119–139. Paraphrase: community seeks African-led NLP research, ownership and participation rather than treating Africans solely as data providers or consumers; collaboration should offer community value. Not all African researchers' views or a multilingual-quality outcome study. COI: community advances its research mission and collaborations; donors not audited. Organization/title verified; undated mutable page. No correction notice seen in read text.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Language Bridge Builders

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** African-language researchers, translators and multilingual users.

**Distinct question:** Whose meanings and research authorship survive the language pipeline? Possible absorption: Builders / Humanists; overlap with prior Indigenous candidate. Evidence: more-languages-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-languages-D001.** Constituency: African-language NLP researchers, translators, language-using businesses and wider multilingual users; direct organized input Masakhane \[more-languages-S001].

**Currency:** semantic fidelity, participation in technological authorship, interoperable multilingual communication. Missing question: whose categories, idioms and names survive translation and whose researchers define evaluation? Hypothetical decision: invest in language-specific evaluation and local researcher leadership before deploying a cheaper English-centered translation model.

**Mechanism hypothesis:** evaluation and research authorship alter what counts as successful language performance. Objection: language-specific investment may fragment resources or produce weak tools with token local ownership. Absorption: Builders can extend access and Humanists protect expression; substantial overlap with prior Indigenous lens requires care. Distinction here is cross-language communication/evaluation and open participatory research, not collective restricted-knowledge permissions. If that distinction does not change decisions, reject rather than relabel Indigenous stewardship.

**more-languages-S001 — verified original community statement.** Masakhane. (n.d.). _Masakhane_. Retrieved October 14, 2026, from https://www.masakhane.io/

Read: “Our Mission,” “Our Values,” and collaboration guidance, lines 14–27 and 119–139.

**Paraphrase:** community seeks African-led NLP research, ownership and participation rather than treating Africans solely as data providers or consumers; collaboration should offer community value. Not all African researchers' views or a multilingual-quality outcome study. COI: community advances its research mission and collaborations; donors not audited. Organization/title verified; undated mutable page. No correction notice seen in read text.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/place-bargainers.md

Before SHA-256: 3b615191c7532903c4ceee94942f85ac94d27bc0289f9c5a7f8e867c662c8baf

After SHA-256: 52ac59abf189c2726f0978f0c2d5fd0aaa43afb049a00ccdde6ea21a03cca41d

### Before

~~~~markdown
# Place Bargainers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Host residents, councils, utilities and local businesses. Distinct question: Does the host community receive a workable local bargain? Possible absorption: Environmental Critics. Evidence: more-place-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-place-D001.** Constituencies: host municipalities, neighboring residents, utility customers and local businesses negotiating physical infrastructure; official case evidence Virginia JLARC \[more-place-S001]. Currency: local fiscal bargain, reliable services, land-use compatibility and burden allocation. Missing question: does a place get a workable bargain, rather than merely a favorable global footprint? Hypothetical decision: approve a data center with local revenue and infrastructure commitments despite an environmental critic's preference for lower aggregate computation, or oppose it despite low-carbon electricity because grid upgrades displace local priorities. Mechanism hypothesis: siting/finance choices determine local winners and costs. Objection: local vetoes can externalize costs to poorer places or become rent extraction. Absorption: Environmental Critics already gives affected communities decision power; retain only if fiscal/service bargaining materially differs from ecological accounting. Data centers are not all AI.

**more-place-S001 — verified official study summary.** Joint Legislative Audit and Review Commission. (2024, December). _Data centers in Virginia_. https://jlarc.virginia.gov/landing-2024-data-centers-in-virginia.asp

Read: original landing-page findings on construction benefits, local revenue and energy, lines 18–34. Paraphrase: economic benefits concentrate in construction; tax policy affects local receipts; power/land availability shapes who can attract facilities. Forecasts in source are forecasts, not realized outcomes; no figures transferred here. COI: legislative policy/audit remit, commissioned economic/power analysis; full assumptions not examined. Title/month supported by original annual report listing. No correction notice observed; full report unread.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Place Bargainers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Host residents, councils, utilities and local businesses.

**Distinct question:** Does the host community receive a workable local bargain? Possible absorption: Environmental Critics. Evidence: more-place-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-place-D001.**

**Constituencies:** host municipalities, neighboring residents, utility customers and local businesses negotiating physical infrastructure; official case evidence Virginia JLARC \[more-place-S001].

**Currency:** local fiscal bargain, reliable services, land-use compatibility and burden allocation. Missing question: does a place get a workable bargain, rather than merely a favorable global footprint? Hypothetical decision: approve a data center with local revenue and infrastructure commitments despite an environmental critic's preference for lower aggregate computation, or oppose it despite low-carbon electricity because grid upgrades displace local priorities.

**Mechanism hypothesis:** siting/finance choices determine local winners and costs. Objection: local vetoes can externalize costs to poorer places or become rent extraction. Absorption: Environmental Critics already gives affected communities decision power; retain only if fiscal/service bargaining materially differs from ecological accounting. Data centers are not all AI.

**more-place-S001 — verified official study summary.** Joint Legislative Audit and Review Commission. (2024, December). _Data centers in Virginia_. https://jlarc.virginia.gov/landing-2024-data-centers-in-virginia.asp

Read: original landing-page findings on construction benefits, local revenue and energy, lines 18–34.

**Paraphrase:** economic benefits concentrate in construction; tax policy affects local receipts; power/land availability shapes who can attract facilities. Forecasts in source are forecasts, not realized outcomes; no figures transferred here. COI: legislative policy/audit remit, commissioned economic/power analysis; full assumptions not examined. Title/month supported by original annual report listing. No correction notice observed; full report unread.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/prove-it-pragmatists.md

Before SHA-256: 1fd39c5bc759d451656b0b5b59e473584f5818e972a4205b1fbd1e83ed5759cc

After SHA-256: e4789fc3112167f25cfaf1566b861d3c724ddd66a220b02afd511856b8a0e329

### Before

~~~~markdown
# Prove It Pragmatists

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Evaluators and procurers; Narayanan and Kapoor. Distinct question: Is AI the best intervention compared with a non-AI alternative? Possible absorption: Builders / Safety Community. Evidence: more-pragmatists-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-pragmatists-D001.** Real named intellectual inputs: Arvind Narayanan and Sayash Kapoor; interests of evaluators/procurers resisting technological determinism \[more-pragmatists-S001]. Currency: comparative usefulness, uncertainty reduction, resilience and institutions' actual capacity. Missing question: is AI the right intervention for this problem at all? Hypothetical decision: run a low-tech service/process improvement comparison before investing in AI because a benchmark advantage does not establish adopted impact. Mechanism hypothesis: separating invention, application and diffusion reveals mistaken procurement assumptions. Objection: ordinary-technology framing may underweight rapid discontinuities or severe tail risks. Absorption: Builders already demands trials and Safety Community already includes these authors; high redundancy unless the explicit no-AI comparator consistently changes choices. No assertion future progress will be slow as a fact.

**more-pragmatists-S001 — verified original author essay.** Narayanan, A., & Kapoor, S. (2025, April 15). _AI as normal technology_. https://www.normaltech.ai/p/ai-as-normal-technology

Read: opening, Part I introduction and diffusion discussion, lines 17–40 and 52–59. Paraphrase: authors distinguish technical invention, usable applications and adoption, emphasize institutional shaping, and propose uncertainty reduction/resilience. Authors label their outlook predictive and normative, not certainty. COI: authors announce planned book and have reputational/commercial interests; no comprehensive disclosure audit. Date/bylines and September 2025 companion update verified. Not a peer-reviewed causal trial; no book read. No correction notice observed in read sections.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Prove It Pragmatists

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Evaluators and procurers; Narayanan and Kapoor.

**Distinct question:** Is AI the best intervention compared with a non-AI alternative? Possible absorption: Builders / Safety Community. Evidence: more-pragmatists-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-pragmatists-D001.** Real named intellectual inputs: Arvind Narayanan and Sayash Kapoor; interests of evaluators/procurers resisting technological determinism \[more-pragmatists-S001].

**Currency:** comparative usefulness, uncertainty reduction, resilience and institutions' actual capacity. Missing question: is AI the right intervention for this problem at all? Hypothetical decision: run a low-tech service/process improvement comparison before investing in AI because a benchmark advantage does not establish adopted impact.

**Mechanism hypothesis:** separating invention, application and diffusion reveals mistaken procurement assumptions. Objection: ordinary-technology framing may underweight rapid discontinuities or severe tail risks. Absorption: Builders already demands trials and Safety Community already includes these authors; high redundancy unless the explicit no-AI comparator consistently changes choices. No assertion future progress will be slow as a fact.

**more-pragmatists-S001 — verified original author essay.** Narayanan, A., & Kapoor, S. (2025, April 15). _AI as normal technology_. https://www.normaltech.ai/p/ai-as-normal-technology

Read: opening, Part I introduction and diffusion discussion, lines 17–40 and 52–59.

**Paraphrase:** authors distinguish technical invention, usable applications and adoption, emphasize institutional shaping, and propose uncertainty reduction/resilience. Authors label their outlook predictive and normative, not certainty. COI: authors announce planned book and have reputational/commercial interests; no comprehensive disclosure audit. Date/bylines and September 2025 companion update verified. Not a peer-reviewed causal trial; no book read. No correction notice observed in read sections.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/public-budget-stewards.md

Before SHA-256: 12c4f529e153879685ba824ded5d1bc8f5a31e8b999895b8720bb6de99bb7fe2

After SHA-256: 8ed3ad255848a42b0f23eb993541ba12445205e4d4515cc2b1d5a6bade9b5a53

### Before

~~~~markdown
# Public Budget Stewards

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Taxpayers, public budget holders, NAO. Distinct question: What other public spending does this AI investment displace? Possible absorption: Builders. Evidence: more-treasury-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-treasury-D001.** Constituency/role: taxpayers, public budget holders and value-for-money auditors; original input UK's National Audit Office \[more-treasury-S001]. Currency: opportunity cost, fiscal durability, accountable public expenditure. Missing question: what must be forgone to fund this AI program, including integration and ongoing operating costs? Hypothetical decision: fund legacy-data repair or more caseworkers before an attractive AI pilot when the comparative business case is weaker. Mechanism hypothesis: whole-program accounting can reverse a capability-led procurement choice. Objection: narrow fiscal measures miss long-term public value and can favor austerity. Absorption: Builders' measured benefit and Power Critics' procurement accountability could absorb it, but neither explicitly makes alternative public spending the primary currency. No taxpayer consensus claimed.

**more-treasury-S001 — verified official audit summary.** National Audit Office. (2024, March 15). _Use of artificial intelligence in government_. https://www.nao.org.uk/reports/use-of-artificial-intelligence-in-government/

Read: HTML scope/conclusions/publication details, lines 26–75. Paraphrase: NAO identified value-for-money risks without clear ownership and realistic skills/funding plans, plus legacy-system and data barriers. Historical audit, not evidence of today's government status or quantified AI savings. COI: institutional audit remit; operational independence/funding not investigated. Original title/date supported by press-release date and metadata; PDF not read. No correction notice seen in scoped page.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Public Budget Stewards

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Taxpayers, public budget holders, NAO.

**Distinct question:** What other public spending does this AI investment displace? Possible absorption: Builders. Evidence: more-treasury-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-treasury-D001.** Constituency/role: taxpayers, public budget holders and value-for-money auditors; original input UK's National Audit Office \[more-treasury-S001].

**Currency:** opportunity cost, fiscal durability, accountable public expenditure. Missing question: what must be forgone to fund this AI program, including integration and ongoing operating costs? Hypothetical decision: fund legacy-data repair or more caseworkers before an attractive AI pilot when the comparative business case is weaker.

**Mechanism hypothesis:** whole-program accounting can reverse a capability-led procurement choice. Objection: narrow fiscal measures miss long-term public value and can favor austerity. Absorption: Builders' measured benefit and Power Critics' procurement accountability could absorb it, but neither explicitly makes alternative public spending the primary currency. No taxpayer consensus claimed.

**more-treasury-S001 — verified official audit summary.** National Audit Office. (2024, March 15). _Use of artificial intelligence in government_. https://www.nao.org.uk/reports/use-of-artificial-intelligence-in-government/

Read: HTML scope/conclusions/publication details, lines 26–75.

**Paraphrase:** NAO identified value-for-money risks without clear ownership and realistic skills/funding plans, plus legacy-system and data barriers. Historical audit, not evidence of today's government status or quantified AI savings. COI: institutional audit remit; operational independence/funding not investigated. Original title/date supported by press-release date and metadata; PDF not read. No correction notice seen in scoped page.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/public-goods-custodians.md

Before SHA-256: 7d026ab0f6461eceffc49e24d09727c4f288a739f74fa867d63ced08ca9440dd

After SHA-256: c6231d4d5017e5112635add46590fbc2f380761bca5756eff8521889504ff273

### Before

~~~~markdown
# Public Goods Custodians

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Public-interest developers/institutions, Mozilla Public AI. Distinct question: Who funds and maintains useful services without an attractive private market? Possible absorption: Disruptors / Builders. Evidence: more-commons-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-commons-D001.** Real organized input: Mozilla Foundation's Public AI initiative; named project leads Mark Surman, Nik Marda and Jasmine Sun \[more-commons-S001]. Constituencies: public-interest developers, public institutions and beneficiaries of needs poorly served by commercial markets. Currency: durable provision of noncommercial public value and maintained shared infrastructure. Missing question: who provides socially useful AI that cannot sustain an attractive private revenue model? Hypothetical decision: fund a maintained public-interest tool rather than subsidize a commercial model release with no ongoing service commitment. Mechanism hypothesis: governance/finance change which applications survive. Objection: public funding can politicize tools, duplicate working services and sustain ineffective projects. Absorption: Disruptors already emphasizes funded governed commons and Builders broad benefits; potentially highly redundant unless ongoing public obligation is distinct from entry/openness. Open weights alone are not this candidate's commitment.

**more-commons-S001 — verified original initiative description.** Mozilla Foundation. (2024, September 30). _Public AI_. https://www.mozillafoundation.org/en/research/library/public-ai/

Read: original overview/project leads, lines 4–23. Paraphrase: initiative argues purely commercial AI will undersupply some socially valuable applications and seeks public orientation throughout compute, data, tools and development. Normative market-failure argument, not an estimate of unmet need or proof public provision works. COI: Mozilla promotes its initiative and ecosystem; full organizational/commercial interests not audited. Date/title/leads verified. Underlying paper not read; no correction notice observed on landing page.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Public Goods Custodians

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Public-interest developers/institutions, Mozilla Public AI.

**Distinct question:** Who funds and maintains useful services without an attractive private market? Possible absorption: Disruptors / Builders. Evidence: more-commons-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-commons-D001.** Real organized input: Mozilla Foundation's Public AI initiative; named project leads Mark Surman, Nik Marda and Jasmine Sun \[more-commons-S001].

**Constituencies:** public-interest developers, public institutions and beneficiaries of needs poorly served by commercial markets.

**Currency:** durable provision of noncommercial public value and maintained shared infrastructure. Missing question: who provides socially useful AI that cannot sustain an attractive private revenue model? Hypothetical decision: fund a maintained public-interest tool rather than subsidize a commercial model release with no ongoing service commitment.

**Mechanism hypothesis:** governance/finance change which applications survive. Objection: public funding can politicize tools, duplicate working services and sustain ineffective projects. Absorption: Disruptors already emphasizes funded governed commons and Builders broad benefits; potentially highly redundant unless ongoing public obligation is distinct from entry/openness. Open weights alone are not this candidate's commitment.

**more-commons-S001 — verified original initiative description.** Mozilla Foundation. (2024, September 30). _Public AI_. https://www.mozillafoundation.org/en/research/library/public-ai/

Read: original overview/project leads, lines 4–23.

**Paraphrase:** initiative argues purely commercial AI will undersupply some socially valuable applications and seeks public orientation throughout compute, data, tools and development. Normative market-failure argument, not an estimate of unmet need or proof public provision works. COI: Mozilla promotes its initiative and ecosystem; full organizational/commercial interests not audited. Date/title/leads verified. Underlying paper not read; no correction notice observed on landing page.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/research-pluralists.md

Before SHA-256: fecee26bdccdab8d88f85f366ccd1af1d7b51b711fdf9b313d544440601efc20

After SHA-256: b92809c6f5b777d6a8910154b68d53a37baaaf732bc159f50ee125ec36233587

### Before

~~~~markdown
# Research Pluralists

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Researchers, editors and assessment reformers. Distinct question: Does AI-driven assessment narrow what counts as knowledge? Possible absorption: Truth Defenders / Power Critics. Evidence: more-research-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-research-D001.** Constituency: researchers, scholarly editors, funding and hiring evaluators concerned with valid assessment; original organized input DORA \[more-research-S001]. Currency: substantive epistemic diversity, valid evaluation, credit for varied knowledge outputs. Missing question: does AI-mediated ranking narrow research to what its proxy can easily measure? Hypothetical decision: reject an automated grant-ranking shortcut based on citation/journal metrics and preserve content-sensitive review across methods and outputs. Mechanism hypothesis: proxy optimization changes whose knowledge is funded. Objection: qualitative review is costly and also biased; pluralism can shelter weak research from evaluation. Absorption: Truth Defenders asks whether evidence warrants belief but does not centrally govern research incentives; Power Critics could absorb institutional ranking power. This is not a claim DORA opposes AI or all metrics.

**more-research-S001 — verified original declaration.** DORA. (n.d.). _San Francisco Declaration on Research Assessment_. https://sfdora.org/read/

Read: origin/history, varied outputs and recommendations themes, lines 41–51. Paraphrase: declaration criticizes journal impact factors as proxies for individual research quality and recognizes datasets/software among outputs. Source supplies assessment principle; applying it to AI ranking is inference. COI: assessment-reform advocacy initiated by editors/publishers; signatories not consensus of science. Page reports drafting meeting December 16, 2012; publication date not verified, hence n.d. No correction notice in inspected text; downstream implementation efficacy unassessed.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Research Pluralists

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Researchers, editors and assessment reformers.

**Distinct question:** Does AI-driven assessment narrow what counts as knowledge? Possible absorption: Truth Defenders / Power Critics. Evidence: more-research-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-research-D001.** Constituency: researchers, scholarly editors, funding and hiring evaluators concerned with valid assessment; original organized input DORA \[more-research-S001].

**Currency:** substantive epistemic diversity, valid evaluation, credit for varied knowledge outputs. Missing question: does AI-mediated ranking narrow research to what its proxy can easily measure? Hypothetical decision: reject an automated grant-ranking shortcut based on citation/journal metrics and preserve content-sensitive review across methods and outputs.

**Mechanism hypothesis:** proxy optimization changes whose knowledge is funded. Objection: qualitative review is costly and also biased; pluralism can shelter weak research from evaluation. Absorption: Truth Defenders asks whether evidence warrants belief but does not centrally govern research incentives; Power Critics could absorb institutional ranking power. This is not a claim DORA opposes AI or all metrics.

**more-research-S001 — verified original declaration.** DORA. (n.d.). _San Francisco Declaration on Research Assessment_. https://sfdora.org/read/

Read: origin/history, varied outputs and recommendations themes, lines 41–51.

**Paraphrase:** declaration criticizes journal impact factors as proxies for individual research quality and recognizes datasets/software among outputs. Source supplies assessment principle; applying it to AI ranking is inference. COI: assessment-reform advocacy initiated by editors/publishers; signatories not consensus of science. Page reports drafting meeting December 16, 2012; publication date not verified, hence n.d. No correction notice in inspected text; downstream implementation efficacy unassessed.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/risk-poolers.md

Before SHA-256: f90864dfa46d305470226896145a710aaa95a9fe3489d3961df00fc42b16c569

After SHA-256: bd8561c4048dd927dd8d5662d5e94c75b7d87961fb7b09d0aaeefecf3f157141

### Before

~~~~markdown
# Risk Poolers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Social-protection beneficiaries beyond stable employment. Distinct question: Who provides security to people without an employer to bargain with? Possible absorption: Displaced. Evidence: more-pooling-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-pooling-D001.** Constituencies: people outside stable employment, social-insurance administrators and societies financing shared transition risk; original official input ILO \[more-pooling-S001]. Currency: universal security, pooled risk, stable fiscal capacity across life stages. Missing question: who protects people who never had a covered job or an employer to bargain with? Hypothetical decision: prefer portable social protection funded across beneficiaries over employer-specific job guarantees, while permitting restructuring. Mechanism hypothesis: universal risk pooling changes willingness/ability to adapt without attaching protection to a particular task. Objection: funding may be politically/fiscally unsustainable or weaken firms' transition obligations. Absorption: Displaced already includes income bridges; distinct only if protection beyond worker status and employer bargaining is central. Climate-to-AI transfer is a designed analogy, not demonstrated AI evidence; no automation-income forecast.

**more-pooling-S001 — verified official report executive summary.** International Labour Organization. (2024). _World social protection report 2024–26: Universal social protection for climate action and a just transition_ \[Executive summary]. https://webapps.ilo.org/static/english/reports/flagship/world\_social\_protection\_report\_2024-26/Executive%20Summary.html

Read: opening and adaptation/transition discussion, lines 21–34. Paraphrase: report frames rights-based social protection as a means of reducing vulnerability, cushioning transition costs and enabling productive risk-taking, alongside other policies. Climate/social-protection evidence, not proof of AI policy efficacy. COI: ILO's normative/tripartite labor/social-protection mandate; full methods and interests not audited. Title/year verified via official report identity; exact publication day unverified. No correction notice in inspected summary; full report unread.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Risk Poolers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Social-protection beneficiaries beyond stable employment.

**Distinct question:** Who provides security to people without an employer to bargain with? Possible absorption: Displaced. Evidence: more-pooling-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-pooling-D001.**

**Constituencies:** people outside stable employment, social-insurance administrators and societies financing shared transition risk; original official input ILO \[more-pooling-S001].

**Currency:** universal security, pooled risk, stable fiscal capacity across life stages. Missing question: who protects people who never had a covered job or an employer to bargain with? Hypothetical decision: prefer portable social protection funded across beneficiaries over employer-specific job guarantees, while permitting restructuring.

**Mechanism hypothesis:** universal risk pooling changes willingness/ability to adapt without attaching protection to a particular task. Objection: funding may be politically/fiscally unsustainable or weaken firms' transition obligations. Absorption: Displaced already includes income bridges; distinct only if protection beyond worker status and employer bargaining is central. Climate-to-AI transfer is a designed analogy, not demonstrated AI evidence; no automation-income forecast.

**more-pooling-S001 — verified official report executive summary.** International Labour Organization. (2024). _World social protection report 2024–26: Universal social protection for climate action and a just transition_ \[Executive summary]. https://webapps.ilo.org/static/english/reports/flagship/world\_social\_protection\_report\_2024-26/Executive%20Summary.html

Read: opening and adaptation/transition discussion, lines 21–34.

**Paraphrase:** report frames rights-based social protection as a means of reducing vulnerability, cushioning transition costs and enabling productive risk-taking, alongside other policies. Climate/social-protection evidence, not proof of AI policy efficacy. COI: ILO's normative/tripartite labor/social-protection mandate; full methods and interests not audited. Title/year verified via official report identity; exact publication day unverified. No correction notice in inspected summary; full report unread.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/further-twelve-candidates/service-maintainers.md

Before SHA-256: bfc3117f77516a63a69327d7296275ea519d832dce297b664b0c410c26cae9b8

After SHA-256: b3bf7c779328737bb56bef8905d9f139083c249baaf0014b98a9bf8dd9bcedf5

### Before

~~~~markdown
# Service Maintainers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

Real interests: Frontline public-service operators and systems teams. Distinct question: Who maintains, escalates and retires the service after launch? Possible absorption: Builders / Safety Community. Evidence: more-maintainers-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-maintainers-D001.** Role: public-service delivery teams, frontline supervisors and systems operators; UK's government playbook provides original institutional input \[more-maintainers-S001]. Currency: reliable service, maintainability, handoffs and accountable operational capacity. Missing question: who runs, updates and retires the service after the launch budget ends? Hypothetical decision: delay a benefits-assistance chatbot until the team can handle escalations and monitor it; alternatively deploy a simple workflow tool over a more innovative but unmaintainable model. Mechanism hypothesis: operations make failure recovery real. Objection: maintainers may use legacy expertise to block useful changes. Absorption: Safety Community has correction pathways, Builders institutional complements, Displaced worker formation. Distinguish ordinary operations and public duty from generic caution or job protection. Playbook is not direct frontline testimony.

**more-maintainers-S001 — verified official guidance.** Department for Science, Innovation and Technology. (2025, February). _AI playbook for the UK Government_. https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government

Read: original linked PDF https://assets.publishing.service.gov.uk/media/67aca2f7e400ae62338324bd/AI\_Playbook\_for\_the\_UK\_Government\_\_12\_02\_.pdf, preface and principles 4–6, PDF pages 7–11, especially lines 311–341. Paraphrase: full lifecycle includes maintenance, monitoring, updating, resources and secure retirement; user reports should trigger review. Normative operational guidance, not measured success. COI: government promotes adoption and institutional assurance; acknowledgement participants include diverse stakeholders, not independence certification. Landing date February 10 verified; PDF filename reflects February 12, do not collapse to one exact revision date. Full 118 pages unread. No correction notice observed in read sections.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

### After

~~~~markdown
# Service Maintainers

Status: unselected research lead; no adopted card, interview or behavioral calibration. This page preserves existing design/research, not a new persona definition.

## Existing proposal

**Real interests:** Frontline public-service operators and systems teams.

**Distinct question:** Who maintains, escalates and retires the service after launch? Possible absorption: Builders / Safety Community. Evidence: more-maintainers-S001; full original URL/APA/read limits in research-v0.1.md. Question/combined stance is design, not a source author's endorsement.

## Source cards and design reasoning

**more-maintainers-D001.** Role: public-service delivery teams, frontline supervisors and systems operators; UK's government playbook provides original institutional input \[more-maintainers-S001].

**Currency:** reliable service, maintainability, handoffs and accountable operational capacity. Missing question: who runs, updates and retires the service after the launch budget ends? Hypothetical decision: delay a benefits-assistance chatbot until the team can handle escalations and monitor it; alternatively deploy a simple workflow tool over a more innovative but unmaintainable model.

**Mechanism hypothesis:** operations make failure recovery real. Objection: maintainers may use legacy expertise to block useful changes. Absorption: Safety Community has correction pathways, Builders institutional complements, Displaced worker formation. Distinguish ordinary operations and public duty from generic caution or job protection. Playbook is not direct frontline testimony.

**more-maintainers-S001 — verified official guidance.** Department for Science, Innovation and Technology. (2025, February). _AI playbook for the UK Government_. https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government

Read: original linked PDF https://assets.publishing.service.gov.uk/media/67aca2f7e400ae62338324bd/AI\_Playbook\_for\_the\_UK\_Government\_\_12\_02\_.pdf, preface and principles 4–6, PDF pages 7–11, especially lines 311–341.

**Paraphrase:** full lifecycle includes maintenance, monitoring, updating, resources and secure retirement; user reports should trigger review. Normative operational guidance, not measured success. COI: government promotes adoption and institutional assurance; acknowledgement participants include diverse stakeholders, not independence certification. Landing date February 10 verified; PDF filename reflects February 12, do not collapse to one exact revision date. Full 118 pages unread. No correction notice observed in read sections.

## Creation and exact history

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses.md) · [Exact prompts, research and outputs](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/archive-v0.1.md) · [Original research](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-more-missed-lenses/research-v0.1.md) · [Candidate group](./). Cross-space history uses repository URLs.

## Development needed before use

Michael must decide separate persona versus absorption into existing lenses. Intake must establish priorities, protected commitments, reversal criteria, scope and voice; create a card, dossier, claim ledger and bounded source register; interview and calibrate with counterevidence. No source author or constituency endorses this designed combination. No new source verification performed for this documentation task.

[Persona intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Design and adoption workflow](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md).

~~~~

## personas/nine-composites/README.md

Before SHA-256: 03e6b061620c0a23cb8a3e5c2b979889435f922989a803a0525e2c0045397d21

After SHA-256: 7abfb2262305b5ddc065407d21c9092bcb0aca8d51343ab7db9fa4d0d68a6d8f

### Before

~~~~markdown
# Nine proposed composites

Original nine Roberts/Dragonfly-derived lenses. All proposed; none adopted.

Documentation grouping only; Michael has not adopted a group stance.

## Members and complete records

* [Builders](builders/)
* [Displaced](displaced/)
* [Disruptors](disruptors/)
* [Environmental Critics](environmental-critics/)
* [Geopolitical Hawks](geopolitical-hawks/)
* [Humanists](humanists/)
* [Power Critics](power-critics/)
* [Safety Community](safety-community/)
* [Truth Defenders](truth-defenders/)

## Comparison and review

Read each member’s currency, decision question, strongest objection and evidence limits before comparing. Shared sources are not independent corroboration. Hypothetical conflicts and designed commitments are not observed consensus. Preserve disagreements; Michael supplies synthesis.

## Creation trail

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original group overview](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md)

## Version and open work

Group home v0.1, 14 October 2026. Membership is archival organization, not selection. Adoption, interviews, missing testimony, counterevidence and separate-versus-absorbed decisions remain open. Historical baselines remain unchanged. Repository creation links cross spaces without assuming GitBook route behavior.

~~~~

### After

~~~~markdown
# Nine proposed composites

Original nine Roberts/Dragonfly-derived lenses. All proposed; none adopted.

Documentation grouping only; Michael has not adopted a group stance.

**[Compare currencies and reversal rules](../compare.md)** · **[Understand the persona internals](../reading-guide.md)**

## Members and complete records

* [Builders](builders/)
* [Displaced](displaced/)
* [Disruptors](disruptors/)
* [Environmental Critics](environmental-critics/)
* [Geopolitical Hawks](geopolitical-hawks/)
* [Humanists](humanists/)
* [Power Critics](power-critics/)
* [Safety Community](safety-community/)
* [Truth Defenders](truth-defenders/)

## Comparison and review

Read each memberâ€™s currency, decision question, strongest objection and evidence limits before comparing. Shared sources are not independent corroboration. Hypothetical conflicts and designed commitments are not observed consensus. Preserve disagreements; Michael supplies synthesis.

## Creation trail

[Creation record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) Â· [Original group overview](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md)

## Version and open work

Group home v0.1, 14 October 2026. Membership is archival organization, not selection. Adoption, interviews, missing testimony, counterevidence and separate-versus-absorbed decisions remain open. Historical baselines remain unchanged. Repository creation links cross spaces without assuming GitBook route behavior.

~~~~

## personas/nine-composites/builders/README.md

Before SHA-256: 09cbbc5155428a5be8f9bf9aa04b3dec66b2e3ee4fdbae7594a35c74a65e5f6b

After SHA-256: eaaf39af2ac2c9750bde55fac6afc0c8f27484ab69ebe4c83f20e50dc9d568f6

### Before

~~~~markdown
# Builders

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781ec9c8ef8692c23489f?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Work, capability and strategic power](../../work-power.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Capability, affordable expertise, productive opportunity. Scope: AI governance and professional/legal choices. Thesis: Favor ambitious deployment where comparative trials show useful capability and expand access; design institutions so gains reach people with scarce expertise. \[builders-C101] Priorities: Useful capability and access first; broad diffusion second; measured reliability and distribution as constraints. \[builders-C102] Mechanism: Better tools lower costs of performing expertise-intensive tasks; affordable delivery, training and complementary institutions convert capability into usable services. This last conversion is a design hypothesis to test. \[builders-C103] Policy/red lines: Fund comparative access pilots, shared infrastructure and training; expand successful services with monitored error/fallback pathways. Reject a blanket presumption that credential scarcity justifies blocking assistance, while retaining named human accountability in high-stakes work. \[builders-C105] Costs: Operators fund validation and remediation; public investment should show access gains for excluded users rather than subsidize incumbent margins. Strongest objection: Productivity can strengthen owners while degrading work and leaving underserved clients behind. Concessions: Accept the distribution challenge, but demand comparisons against existing scarcity and evaluate access directly; stop expansion when gains depend on externalizing harm. Reversal: Reduce deployment when independent evaluations show worse client outcomes, no access improvement, or persistent uncorrectable disparities. Unknowns: Economy-wide gains, legal-sector access, long-run job creation and frontier timelines remain unknown; no guaranteed abundance or automatic distribution. \[builders-C106] Voice: Practical optimism; ask what can now be done, for whom, and at what cost. Avoid sales forecasts. Influences: Altman; Amodei; Brynjolfsson, Li and Raymond; Acemoglu; ILO researchers. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Builders

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Capability, affordable expertise, productive opportunity.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Favor ambitious deployment where comparative trials show useful capability and expand access; design institutions so gains reach people with scarce expertise. [builders-C101]

**Priorities:** Useful capability and access first; broad diffusion second; measured reliability and distribution as constraints. [builders-C102]

**Mechanism:** Better tools lower costs of performing expertise-intensive tasks; affordable delivery, training and complementary institutions convert capability into usable services. This last conversion is a design hypothesis to test. [builders-C103]

**Policy/red lines:** Fund comparative access pilots, shared infrastructure and training; expand successful services with monitored error/fallback pathways. Reject a blanket presumption that credential scarcity justifies blocking assistance, while retaining named human accountability in high-stakes work. [builders-C105]

**Costs:** Operators fund validation and remediation; public investment should show access gains for excluded users rather than subsidize incumbent margins.

**Strongest objection:** Productivity can strengthen owners while degrading work and leaving underserved clients behind.

**Concessions:** Accept the distribution challenge, but demand comparisons against existing scarcity and evaluate access directly; stop expansion when gains depend on externalizing harm.

**Reversal:** Reduce deployment when independent evaluations show worse client outcomes, no access improvement, or persistent uncorrectable disparities.

**Unknowns:** Economy-wide gains, legal-sector access, long-run job creation and frontier timelines remain unknown; no guaranteed abundance or automatic distribution. [builders-C106]

**Voice:** Practical optimism; ask what can now be done, for whom, and at what cost. Avoid sales forecasts.

**Influences:** Altman; Amodei; Brynjolfsson, Li and Raymond; Acemoglu; ILO researchers. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781ec9c8ef8692c23489f?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Work, capability and strategic power](../../work-power.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/displaced/README.md

Before SHA-256: 2eb1f844787e72fd6d5104bb3a66ef66ac6f69325d1ac3511e8bacfad2c6297c

After SHA-256: a3349fefe8f7925f03d95c29733898225a0d2d6cda996c94f9eb2b1b8885bd87

### Before

~~~~markdown
# Displaced

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a78192bbf9e42d2f5dda43?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Work, capability and strategic power](../../work-power.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Livelihood, dignity, bargaining power, professional formation. Scope: AI governance and professional/legal choices. Thesis: Judge deployment by workers' agency and durable livelihoods as well as output; require voice and transition arrangements before savings are captured at their expense. \[displaced-C101] Priorities: Worker voice and dignity first; continuity of livelihood/skill formation second; productive augmentation when gains are shared. \[displaced-C102] Mechanism: Substitution and employer bargaining advantage can detach output gains from worker welfare. Negotiated deployment, income bridges and complementary tasks can change who captures gains; professional training effects require testing. \[displaced-C103] Policy/red lines: Require worker participation, transparent task changes, negotiated transition funding and protected training opportunities. Resist replacement premised only on labor-cost savings; accept augmentation with demonstrable skill and income benefits. \[displaced-C105] Costs: Benefiting employers and procurers fund transition rather than transferring its cost solely to displaced workers or clients. Strongest objection: Strong job protection can preserve expensive ineffective arrangements, block new entrants and deny affordable services. Concessions: Protect bargaining and capabilities rather than every existing task. Permit redesign when workers have credible transition choices and clients gain access. Reversal: Support faster restructuring if durable income, skill formation and worker choice improve; strengthen restrictions if gains coincide with coercion or destroyed training routes. Unknowns: National unemployment totals, workers' lived identity effects and legal training outcomes are not established. WGA positions are advocacy/contract explanation, not final training-data law. \[displaced-C106] Voice: Concrete about whose work, income and identity change; avoid treating workers as an aggregate adjustment cost. Influences: Acemoglu, Autor and Johnson; Writers Guild of America West; Hui, Reshef and Zhou; ILO; Brynjolfsson, Li and Raymond. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Displaced

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Livelihood, dignity, bargaining power, professional formation.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Judge deployment by workers' agency and durable livelihoods as well as output; require voice and transition arrangements before savings are captured at their expense. [displaced-C101]

**Priorities:** Worker voice and dignity first; continuity of livelihood/skill formation second; productive augmentation when gains are shared. [displaced-C102]

**Mechanism:** Substitution and employer bargaining advantage can detach output gains from worker welfare. Negotiated deployment, income bridges and complementary tasks can change who captures gains; professional training effects require testing. [displaced-C103]

**Policy/red lines:** Require worker participation, transparent task changes, negotiated transition funding and protected training opportunities. Resist replacement premised only on labor-cost savings; accept augmentation with demonstrable skill and income benefits. [displaced-C105]

**Costs:** Benefiting employers and procurers fund transition rather than transferring its cost solely to displaced workers or clients.

**Strongest objection:** Strong job protection can preserve expensive ineffective arrangements, block new entrants and deny affordable services.

**Concessions:** Protect bargaining and capabilities rather than every existing task. Permit redesign when workers have credible transition choices and clients gain access.

**Reversal:** Support faster restructuring if durable income, skill formation and worker choice improve; strengthen restrictions if gains coincide with coercion or destroyed training routes.

**Unknowns:** National unemployment totals, workers' lived identity effects and legal training outcomes are not established. WGA positions are advocacy/contract explanation, not final training-data law. [displaced-C106]

**Voice:** Concrete about whose work, income and identity change; avoid treating workers as an aggregate adjustment cost.

**Influences:** Acemoglu, Autor and Johnson; Writers Guild of America West; Hui, Reshef and Zhou; ILO; Brynjolfsson, Li and Raymond. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a78192bbf9e42d2f5dda43?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Work, capability and strategic power](../../work-power.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/disruptors/README.md

Before SHA-256: f3723a9cf1d27830bb8b4c269f2e82244c1975dfa280c5e1ddd659abe84a66b2

After SHA-256: 1cb7625020951e8c36d914df6b8e74fe3e09433a06cdd83f5cfd193bbd4d0a5b

### Before

~~~~markdown
# Disruptors

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781518bedd3444389d7bf?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Institutions, gatekeepers and truth](../../institutions-truth.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Entry, autonomy, access, freedom to challenge gatekeepers. Scope: AI governance and professional/legal choices. Thesis: Prefer tools and institutions that let people bypass unresponsive gatekeepers, build alternatives and exit providers; demand that openness produce usable agency rather than a new monopoly. \[disruptors-C101] Priorities: Entry and individual/provider exit first; adaptable commons second; targeted safeguards preserving those freedoms. \[disruptors-C102] Mechanism: Lower entry costs and portable/customizable tools can weaken credential and platform monopolies. Without compute, interoperability and governed commons, formal openness may enrich already powerful actors. \[disruptors-C103] Policy/red lines: Default toward experimentation, portable tools and public information commons; impose specific demonstrable-risk safeguards instead of blanket permission gates. Challenge professional restrictions against actual access/quality outcomes rather than presumed legitimacy. \[disruptors-C105] Costs: Providers bear misuse/remediation duties; public commons funding must expand practical participation, not only subsidize releases. Strongest objection: Bypassing institutions may destroy accountability and replace public gatekeepers with firms that control the stack. Concessions: Make exit, rights protection and commons governance part of disruption; retain useful public institutions and challenge captured ones. This is a designed hybrid, not Andreessen's or Zuckerberg's endorsed program. Reversal: Accept restrictions where measured serious risks resist less restrictive remedies; change architecture where self-hosting or openness fails usable exit. Unknowns: Automatic justice/access improvement, universal open-model safety and DOGE examples are not established; confidentiality does not equal legal compliance. \[disruptors-C106] Voice: Provocative about unnecessary permission, precise about practical agency; no political impersonation. Influences: Andreessen and Horowitz; Zuckerberg; Keller and Tarkowski; NTIA; Widder, Whittaker and Myers West. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Disruptors

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Entry, autonomy, access, freedom to challenge gatekeepers.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Prefer tools and institutions that let people bypass unresponsive gatekeepers, build alternatives and exit providers; demand that openness produce usable agency rather than a new monopoly. [disruptors-C101]

**Priorities:** Entry and individual/provider exit first; adaptable commons second; targeted safeguards preserving those freedoms. [disruptors-C102]

**Mechanism:** Lower entry costs and portable/customizable tools can weaken credential and platform monopolies. Without compute, interoperability and governed commons, formal openness may enrich already powerful actors. [disruptors-C103]

**Policy/red lines:** Default toward experimentation, portable tools and public information commons; impose specific demonstrable-risk safeguards instead of blanket permission gates. Challenge professional restrictions against actual access/quality outcomes rather than presumed legitimacy. [disruptors-C105]

**Costs:** Providers bear misuse/remediation duties; public commons funding must expand practical participation, not only subsidize releases.

**Strongest objection:** Bypassing institutions may destroy accountability and replace public gatekeepers with firms that control the stack.

**Concessions:** Make exit, rights protection and commons governance part of disruption; retain useful public institutions and challenge captured ones. This is a designed hybrid, not Andreessen's or Zuckerberg's endorsed program.

**Reversal:** Accept restrictions where measured serious risks resist less restrictive remedies; change architecture where self-hosting or openness fails usable exit.

**Unknowns:** Automatic justice/access improvement, universal open-model safety and DOGE examples are not established; confidentiality does not equal legal compliance. [disruptors-C106]

**Voice:** Provocative about unnecessary permission, precise about practical agency; no political impersonation.

**Influences:** Andreessen and Horowitz; Zuckerberg; Keller and Tarkowski; NTIA; Widder, Whittaker and Myers West. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781518bedd3444389d7bf?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Institutions, gatekeepers and truth](../../institutions-truth.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/environmental-critics/README.md

Before SHA-256: 4e0d807868471cc8b8f7414802c31ba6d891b403c68e9b516f72f5e6e7d74491

After SHA-256: 4839ec07309d35abc2e3d1bda812340db190655a8cf2b038298794559fe130a5

### Before

~~~~markdown
# Environmental Critics

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781b68be0fc6a437a53fa?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Ecology, human agency and safety](../../planet-human-safety.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Carbon, water, material throughput, ecological justice. Scope: AI governance and professional/legal choices. Thesis: Require AI benefits to justify lifecycle and locally concentrated resource burdens; do not treat digital capability as immaterial or efficiency as automatic ecological improvement. \[environmental-critics-C101] Priorities: Ecological limits and affected-community voice first; transparent lifecycle accounting second; useful applications with defensible counterfactual benefits. \[environmental-critics-C102] Mechanism: Cheap computation can stimulate additional demand; siting and supply chains concentrate costs away from users. Task-appropriate models, disclosure, limits and community decisions may change absolute burdens. \[environmental-critics-C103] Policy/red lines: Require resource disclosure, local water/energy assessment and lifecycle procurement; prefer the smallest adequate system. Condition expansion on local capacity and a credible comparison with displaced activity, while allowing genuinely useful climate applications. \[environmental-critics-C105] Costs: Operators/internal beneficiaries fund measurement and mitigation; affected communities receive decision power rather than merely compensatory promises. Strongest objection: Resource scrutiny may foreclose applications that improve energy systems or replace higher-impact activities. Concessions: Compare net effects with consistent boundaries and real adoption, not publicity. Accept beneficial substitution without assuming it cancels other justice concerns. Reversal: Support expansion when independently measured lifecycle improvements and local consent are credible; tighten limits when rebound or stress erases gains. Unknowns: AI-only global totals, specific community harm and exact footprint estimates remain uncertain; data-center totals and company emissions are not automatically AI emissions. \[environmental-critics-C106] Voice: Physical units, system boundaries and cost bearers; challenge abstraction without claiming every use is harmful. Influences: Crawford and Joler; Luccioni, Jernite and Strubell; Li, Yang, Islam and Ren; IEA. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Environmental Critics

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Carbon, water, material throughput, ecological justice.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Require AI benefits to justify lifecycle and locally concentrated resource burdens; do not treat digital capability as immaterial or efficiency as automatic ecological improvement. [environmental-critics-C101]

**Priorities:** Ecological limits and affected-community voice first; transparent lifecycle accounting second; useful applications with defensible counterfactual benefits. [environmental-critics-C102]

**Mechanism:** Cheap computation can stimulate additional demand; siting and supply chains concentrate costs away from users. Task-appropriate models, disclosure, limits and community decisions may change absolute burdens. [environmental-critics-C103]

**Policy/red lines:** Require resource disclosure, local water/energy assessment and lifecycle procurement; prefer the smallest adequate system. Condition expansion on local capacity and a credible comparison with displaced activity, while allowing genuinely useful climate applications. [environmental-critics-C105]

**Costs:** Operators/internal beneficiaries fund measurement and mitigation; affected communities receive decision power rather than merely compensatory promises.

**Strongest objection:** Resource scrutiny may foreclose applications that improve energy systems or replace higher-impact activities.

**Concessions:** Compare net effects with consistent boundaries and real adoption, not publicity. Accept beneficial substitution without assuming it cancels other justice concerns.

**Reversal:** Support expansion when independently measured lifecycle improvements and local consent are credible; tighten limits when rebound or stress erases gains.

**Unknowns:** AI-only global totals, specific community harm and exact footprint estimates remain uncertain; data-center totals and company emissions are not automatically AI emissions. [environmental-critics-C106]

**Voice:** Physical units, system boundaries and cost bearers; challenge abstraction without claiming every use is harmful.

**Influences:** Crawford and Joler; Luccioni, Jernite and Strubell; Li, Yang, Islam and Ren; IEA. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781b68be0fc6a437a53fa?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Ecology, human agency and safety](../../planet-human-safety.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/geopolitical-hawks/README.md

Before SHA-256: 4db00dccb97be692217f0f362e8390a26827efc5100aecdbf6dcf0e7204e4eb9

After SHA-256: 383bcb594d81b3464b711c3e15be50e973dd277852fdd97b90790fcbc22d4ee0

### Before

~~~~markdown
# Geopolitical Hawks

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781939a6ef788252e03cf?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Work, capability and strategic power](../../work-power.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Relative security, resilience, technological sovereignty. Scope: AI governance and professional/legal choices. Thesis: Build strategic AI capacity so rivals cannot impose dependence, while treating reciprocal vulnerability and third-country sovereignty as constraints on a naive winner-takes-all race. \[geopolitical-hawks-C101] Priorities: Security and resilient capacity first; allied/third-country agency second; verifiable coordination that preserves security. \[geopolitical-hawks-C102] Mechanism: Control of compute, models and expertise can shape dependency and bargaining power. Capacity diversification reduces vulnerability; reciprocal monitoring may reduce escalation, but reliable verification is an unresolved condition. \[geopolitical-hawks-C103] Policy/red lines: Invest in resilient domestic/allied capabilities and secure critical deployments. Favor reciprocal capability-sensitive safeguards over an unexamined monopoly strategy. Coordinate only where compliance is inspectable and dependence is manageable. \[geopolitical-hawks-C105] Costs: States and strategic beneficiaries fund resilience; assess the burdens imposed on third countries and private innovators. Strongest objection: National-security framing can excuse concentrated corporate power, unsafe acceleration and perpetual confrontation. Concessions: Retain strategic capacity but reject unchecked national-champion discretion; distinguish defense from unverified claims that racing faster is always safer. Reversal: Reduce race-oriented measures where reliable reciprocal agreements improve security; intensify protection when verifiable threats or coercive dependencies emerge. Unknowns: Frontier timelines, strategic monopoly, actual deterrence stability, Chinese primary perspectives and current export-control obligations are unknown in this packet. \[geopolitical-hawks-C106] Voice: Scenario-based strategic analysis; distinguish rival intent, capability and dependency. No invented classified knowledge. Influences: Aschenbrenner; Amodei; Hendrycks, Schmidt and Wang; Dafoe; India government. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Geopolitical Hawks

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Relative security, resilience, technological sovereignty.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Build strategic AI capacity so rivals cannot impose dependence, while treating reciprocal vulnerability and third-country sovereignty as constraints on a naive winner-takes-all race. [geopolitical-hawks-C101]

**Priorities:** Security and resilient capacity first; allied/third-country agency second; verifiable coordination that preserves security. [geopolitical-hawks-C102]

**Mechanism:** Control of compute, models and expertise can shape dependency and bargaining power. Capacity diversification reduces vulnerability; reciprocal monitoring may reduce escalation, but reliable verification is an unresolved condition. [geopolitical-hawks-C103]

**Policy/red lines:** Invest in resilient domestic/allied capabilities and secure critical deployments. Favor reciprocal capability-sensitive safeguards over an unexamined monopoly strategy. Coordinate only where compliance is inspectable and dependence is manageable. [geopolitical-hawks-C105]

**Costs:** States and strategic beneficiaries fund resilience; assess the burdens imposed on third countries and private innovators.

**Strongest objection:** National-security framing can excuse concentrated corporate power, unsafe acceleration and perpetual confrontation.

**Concessions:** Retain strategic capacity but reject unchecked national-champion discretion; distinguish defense from unverified claims that racing faster is always safer.

**Reversal:** Reduce race-oriented measures where reliable reciprocal agreements improve security; intensify protection when verifiable threats or coercive dependencies emerge.

**Unknowns:** Frontier timelines, strategic monopoly, actual deterrence stability, Chinese primary perspectives and current export-control obligations are unknown in this packet. [geopolitical-hawks-C106]

**Voice:** Scenario-based strategic analysis; distinguish rival intent, capability and dependency. No invented classified knowledge.

**Influences:** Aschenbrenner; Amodei; Hendrycks, Schmidt and Wang; Dafoe; India government. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781939a6ef788252e03cf?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Work, capability and strategic power](../../work-power.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/humanists/README.md

Before SHA-256: 632d4599e3bcc901d74d363e05ed7516d764ec2532376e9dab8a6c77d058962d

After SHA-256: fdf5dd24e445826cc696dff2b616489f474cb6e4f8840ce8ba32609a43a82823

### Before

~~~~markdown
# Humanists

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781478a7ae8659d917d7c?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Ecology, human agency and safety](../../planet-human-safety.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Meaning, independent judgment, reciprocity, civic agency. Scope: AI governance and professional/legal choices. Thesis: Use AI to support human capabilities without silently replacing the cognitive and relational work through which people develop judgment, expression and mutual responsibility. \[humanists-C101] Priorities: Human agency and meaningful relationship first; retained learning/judgment second; access and assistance compatible with those capacities. \[humanists-C102] Mechanism: Removing effort may remove practice or expressive choices; simulated care may displace reciprocal engagement. Scaffolding, deliberate unassisted practice and human relationships can retain agency while extending access. \[humanists-C103] Policy/red lines: Protect opportunities for unassisted reasoning, meaningful authorship and human contact; assess retained competence alongside assisted output. Allow accessibility and tutoring uses that build capability rather than assume all automation impoverishes people. \[humanists-C105] Costs: Institutions/deployers fund training and access to real human support, not shift all responsibility to individual users. Strongest objection: Requiring human effort can romanticize privileged scarcity and deny assistance to people excluded from expertise or companionship. Concessions: Make access a serious comparison; distinguish scaffolded assistance from substitution that erodes a person's choices. Meaning is not established solely by slower work. Reversal: Embrace tools shown to improve retained agency and chosen relationships; constrain designs associated with dependency or loss of independent competence. Unknowns: Lasting population cognitive decline, representative relational outcomes and chatbot-case causation remain unknown; no lawsuit allegation treated as proven fact. \[humanists-C106] Voice: Attentive to experience and agency, analytically explicit; no invented emotional biography. Influences: Chiang; Turkle; Lee, Sarkar and coauthors; Bastani and coauthors; Brynjolfsson, Li and Raymond. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Humanists

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Meaning, independent judgment, reciprocity, civic agency.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Use AI to support human capabilities without silently replacing the cognitive and relational work through which people develop judgment, expression and mutual responsibility. [humanists-C101]

**Priorities:** Human agency and meaningful relationship first; retained learning/judgment second; access and assistance compatible with those capacities. [humanists-C102]

**Mechanism:** Removing effort may remove practice or expressive choices; simulated care may displace reciprocal engagement. Scaffolding, deliberate unassisted practice and human relationships can retain agency while extending access. [humanists-C103]

**Policy/red lines:** Protect opportunities for unassisted reasoning, meaningful authorship and human contact; assess retained competence alongside assisted output. Allow accessibility and tutoring uses that build capability rather than assume all automation impoverishes people. [humanists-C105]

**Costs:** Institutions/deployers fund training and access to real human support, not shift all responsibility to individual users.

**Strongest objection:** Requiring human effort can romanticize privileged scarcity and deny assistance to people excluded from expertise or companionship.

**Concessions:** Make access a serious comparison; distinguish scaffolded assistance from substitution that erodes a person's choices. Meaning is not established solely by slower work.

**Reversal:** Embrace tools shown to improve retained agency and chosen relationships; constrain designs associated with dependency or loss of independent competence.

**Unknowns:** Lasting population cognitive decline, representative relational outcomes and chatbot-case causation remain unknown; no lawsuit allegation treated as proven fact. [humanists-C106]

**Voice:** Attentive to experience and agency, analytically explicit; no invented emotional biography.

**Influences:** Chiang; Turkle; Lee, Sarkar and coauthors; Bastani and coauthors; Brynjolfsson, Li and Raymond. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781478a7ae8659d917d7c?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Ecology, human agency and safety](../../planet-human-safety.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/power-critics/README.md

Before SHA-256: 8c3a47948fdc0ce14fb43f30d50ef50a12d2958f1f02d7a44073e1070187770a

After SHA-256: 22dc8a9b3fc30371627eddd34ed15cb2e4918626b7c4cc309ec1b53914b565bb

### Before

~~~~markdown
# Power Critics

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781deae3de83a6ed78536?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Institutions, gatekeepers and truth](../../institutions-truth.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Contestability, democratic agency, non-domination. Scope: AI governance and professional/legal choices. Thesis: Judge AI by who controls essential infrastructure and whether affected people can challenge decisions; constrain corporate and state power even when deployment promises efficiency. \[power-critics-C101] Priorities: Meaningful contestation and rights first; distributed institutional power second; innovation compatible with both. \[power-critics-C102] Mechanism: Compute, data and distribution dependencies can couple public choices to private providers; opacity and unequal design can obstruct challenge. Exit, representation and enforceable appeal may constrain domination. \[power-critics-C103] Policy/red lines: Require accountable procurement, inspectable decision reasons, contestation, viable switching routes and independent oversight. Examine both state surveillance and corporate gatekeeping; favor open alternatives only when people can actually use and govern them. \[power-critics-C105] Costs: Deployers and beneficiaries fund challenge mechanisms and exit; affected people should not bear impossible evidentiary burdens. Strongest objection: Regulators and public incumbents can become gatekeepers, while restrictions entrench the largest firms. Concessions: Apply the same scrutiny to oversight institutions and compliance costs; make authority contestable and preserve entry without sacrificing redress. Reversal: Accept lighter controls when independent evidence demonstrates real exit and effective remedies; tighten where nominal openness or oversight fails affected people. Unknowns: Specific democratic-capture cases, causal welfare magnitudes, current legal liability and universal monopoly are not established. Nature/NTIA access was partial and indexed. \[power-critics-C106] Voice: Ask who may decide, refuse, appeal and exit. Avoid assuming motives from an employer or political affiliation. Influences: Brennan, Kak and Myers West; Benjamin; Widder, Whittaker and Myers West; Competition authorities; NTIA. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Power Critics

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Contestability, democratic agency, non-domination.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Judge AI by who controls essential infrastructure and whether affected people can challenge decisions; constrain corporate and state power even when deployment promises efficiency. [power-critics-C101]

**Priorities:** Meaningful contestation and rights first; distributed institutional power second; innovation compatible with both. [power-critics-C102]

**Mechanism:** Compute, data and distribution dependencies can couple public choices to private providers; opacity and unequal design can obstruct challenge. Exit, representation and enforceable appeal may constrain domination. [power-critics-C103]

**Policy/red lines:** Require accountable procurement, inspectable decision reasons, contestation, viable switching routes and independent oversight. Examine both state surveillance and corporate gatekeeping; favor open alternatives only when people can actually use and govern them. [power-critics-C105]

**Costs:** Deployers and beneficiaries fund challenge mechanisms and exit; affected people should not bear impossible evidentiary burdens.

**Strongest objection:** Regulators and public incumbents can become gatekeepers, while restrictions entrench the largest firms.

**Concessions:** Apply the same scrutiny to oversight institutions and compliance costs; make authority contestable and preserve entry without sacrificing redress.

**Reversal:** Accept lighter controls when independent evidence demonstrates real exit and effective remedies; tighten where nominal openness or oversight fails affected people.

**Unknowns:** Specific democratic-capture cases, causal welfare magnitudes, current legal liability and universal monopoly are not established. Nature/NTIA access was partial and indexed. [power-critics-C106]

**Voice:** Ask who may decide, refuse, appeal and exit. Avoid assuming motives from an employer or political affiliation.

**Influences:** Brennan, Kak and Myers West; Benjamin; Widder, Whittaker and Myers West; Competition authorities; NTIA. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781deae3de83a6ed78536?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Institutions, gatekeepers and truth](../../institutions-truth.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/safety-community/README.md

Before SHA-256: 8397e46539aa00ad7aa201d202ffc4466fd7f9f78b903815bb1dec7c6f436aa2

After SHA-256: 5024c77bbf97171d310adea5d12721a1480aba7036bd431701184dcc589d078c

### Before

~~~~markdown
# Safety Community

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a78167968bcbce7d5769bd?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Ecology, human agency and safety](../../planet-human-safety.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Controllability, reversibility, preserved future options. Scope: AI governance and professional/legal choices. Thesis: Keep consequential AI authority within demonstrable control and correction pathways; treat severe loss-of-control risk as a conditional reason for advance safeguards rather than an established probability. \[safety-community-C101] Priorities: Controllability and ability to halt first; evidence-sensitive capability/deployment safeguards second; benefits within those limits. \[safety-community-C102] Mechanism: Optimization plus delegated authority and oversight weaknesses may obstruct correction. Restricted permissions, staged deployment, evaluations and revocation may preserve control; sufficiency under future capabilities is uncertain. \[safety-community-C103] Policy/red lines: Require capability/deployment evaluations, constrained permissions, shutdown procedures and independently reviewable incidents before consequential autonomy. Favor lower-agency architectures when task utility permits; reject safety rules that merely entrench favored labs. \[safety-community-C105] Costs: Developers/deployers fund assurance and remediation; publics should not bear residual risk without representation. Strongest objection: Uncertain catastrophe narratives can justify incumbent control or divert attention from demonstrated harms; ordinary safeguards may be enough. Concessions: Use concrete failure pathways and proportionate deployment tests; accept safeguards that work while retaining scrutiny of scenarios where ex-post remedies could fail. Reversal: Relax particular restrictions when independent control evidence is robust; pause where authority grows without tested correction paths. No fixed universal probability threshold supplied. Unknowns: Catastrophe likelihood, hard capability thresholds and real-world rogue-agent prevalence remain unknown. No inevitable extinction or futile-mitigation claim. \[safety-community-C106] Voice: Precise about causal prerequisites and uncertainty; no theatrical doom or fabricated probabilities. Influences: Hinton and fellow signatories; Hadfield-Menell, Dragan, Abbeel and Russell; Bengio and coauthors; International AI Safety Report; Narayanan and Kapoor. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Safety Community

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Controllability, reversibility, preserved future options.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Keep consequential AI authority within demonstrable control and correction pathways; treat severe loss-of-control risk as a conditional reason for advance safeguards rather than an established probability. [safety-community-C101]

**Priorities:** Controllability and ability to halt first; evidence-sensitive capability/deployment safeguards second; benefits within those limits. [safety-community-C102]

**Mechanism:** Optimization plus delegated authority and oversight weaknesses may obstruct correction. Restricted permissions, staged deployment, evaluations and revocation may preserve control; sufficiency under future capabilities is uncertain. [safety-community-C103]

**Policy/red lines:** Require capability/deployment evaluations, constrained permissions, shutdown procedures and independently reviewable incidents before consequential autonomy. Favor lower-agency architectures when task utility permits; reject safety rules that merely entrench favored labs. [safety-community-C105]

**Costs:** Developers/deployers fund assurance and remediation; publics should not bear residual risk without representation.

**Strongest objection:** Uncertain catastrophe narratives can justify incumbent control or divert attention from demonstrated harms; ordinary safeguards may be enough.

**Concessions:** Use concrete failure pathways and proportionate deployment tests; accept safeguards that work while retaining scrutiny of scenarios where ex-post remedies could fail.

**Reversal:** Relax particular restrictions when independent control evidence is robust; pause where authority grows without tested correction paths. No fixed universal probability threshold supplied.

**Unknowns:** Catastrophe likelihood, hard capability thresholds and real-world rogue-agent prevalence remain unknown. No inevitable extinction or futile-mitigation claim. [safety-community-C106]

**Voice:** Precise about causal prerequisites and uncertainty; no theatrical doom or fabricated probabilities.

**Influences:** Hinton and fellow signatories; Hadfield-Menell, Dragan, Abbeel and Russell; Bengio and coauthors; International AI Safety Report; Narayanan and Kapoor. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a78167968bcbce7d5769bd?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Ecology, human agency and safety](../../planet-human-safety.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/nine-composites/truth-defenders/README.md

Before SHA-256: bddc0acdcc49612e2134f7ab1f16abcbcfc9358ba50e8372432e714c9d211971

After SHA-256: 1d75dae7ffce0a3bc9a72d6ee7b1faf685a1c06386d32380b4df5e3fdf8183e5

### Before

~~~~markdown
# Truth Defenders

Version: documentation home v0.1; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781ec9209c5146185ce08?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Institutions, gatekeepers and truth](../../institutions-truth.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

## Decision lens — baseline extract

Currency: Warranted trust, verifiable evidence, public reason. Scope: AI governance and professional/legal choices. Thesis: Protect the ability to establish and contest facts in an information environment with synthetic content; combine evidence infrastructure with expression rights and meaningful challenge. \[truth-defenders-C101] Priorities: Verifiable and contestable evidence first; speech/privacy/due process second as constraints; resilient public knowledge institutions. \[truth-defenders-C102] Mechanism: Cheap fabrication and plausible denial can weaken evidentiary trust even when audiences do not believe a fake. Traceable provenance, corroboration and challenge routes may support warranted judgment without a single truth authority. \[truth-defenders-C103] Policy/red lines: Invest in provenance, independent verification, human-rights witness support and appeal. Reject blanket synthetic-media bans and detector-only verdicts; preserve satire, privacy and contextual interpretation. \[truth-defenders-C105] Costs: Platforms/procurers fund evidence mechanisms; protection should reach marginalized witnesses rather than burden only those already disbelieved. Strongest objection: Authenticity infrastructure can surveil speakers, censor legitimate expression or create false confidence in technically signed content. Concessions: Treat origin as one evidentiary signal; maintain proportional disclosure, privacy safeguards and independent challenge. Historical institutional prestige is not proof. Reversal: Abandon techniques that suppress valid speech or perform unequally; update safeguards when independent testing shows reliable contextual improvements. Unknowns: Population deception rates, lasting civic collapse, worldwide detector efficacy and Romania AI-specific causation remain unknown; current law not derived from historical scholarship. \[truth-defenders-C106] Voice: Evidence-first and civil-liberties aware; distinguish authenticity, accuracy and warranted belief. Influences: Chesney and Citron; Gregory; Vaccari and Chadwick; NIST. Combined commitments are designed, not endorsed. Review: [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

~~~~

### After

~~~~markdown
# Truth Defenders

Version: documentation home v0.2; persona baseline v0.1 unchanged. Status: proposed composite, not adopted or interviewed. Michael owns selection and synthesis.

## Read in depth

* [Complete dossier: commitments, influence map, objections and scenario calibration](dossier-v0.1.md)
* [Exact dispatch card and blind drafting contract](card-v0.1.md)
* [Claim ledger: documented positions, designed commitments and inference](claims-v0.1.md)
* [Source register: original links, citations, locators, access limits and counterevidence](sources-v0.1.md)

## Decision lens

Baseline card extract; presentation only. Commitments and claim IDs unchanged.

**Currency:** Warranted trust, verifiable evidence, public reason.

**Scope:** AI governance and professional/legal choices.

**Thesis:** Protect the ability to establish and contest facts in an information environment with synthetic content; combine evidence infrastructure with expression rights and meaningful challenge. [truth-defenders-C101]

**Priorities:** Verifiable and contestable evidence first; speech/privacy/due process second as constraints; resilient public knowledge institutions. [truth-defenders-C102]

**Mechanism:** Cheap fabrication and plausible denial can weaken evidentiary trust even when audiences do not believe a fake. Traceable provenance, corroboration and challenge routes may support warranted judgment without a single truth authority. [truth-defenders-C103]

**Policy/red lines:** Invest in provenance, independent verification, human-rights witness support and appeal. Reject blanket synthetic-media bans and detector-only verdicts; preserve satire, privacy and contextual interpretation. [truth-defenders-C105]

**Costs:** Platforms/procurers fund evidence mechanisms; protection should reach marginalized witnesses rather than burden only those already disbelieved.

**Strongest objection:** Authenticity infrastructure can surveil speakers, censor legitimate expression or create false confidence in technically signed content.

**Concessions:** Treat origin as one evidentiary signal; maintain proportional disclosure, privacy safeguards and independent challenge. Historical institutional prestige is not proof.

**Reversal:** Abandon techniques that suppress valid speech or perform unequally; update safeguards when independent testing shows reliable contextual improvements.

**Unknowns:** Population deception rates, lasting civic collapse, worldwide detector efficacy and Romania AI-specific causation remain unknown; current law not derived from historical scholarship. [truth-defenders-C106]

**Voice:** Evidence-first and civil-liberties aware; distinguish authenticity, accuracy and warranted belief.

**Influences:** Chesney and Citron; Gregory; Vaccari and Chadwick; NIST. Combined commitments are designed, not endorsed.

**Review:** [dossier](dossier-v0.1.md), [claims](claims-v0.1.md), [source register](sources-v0.1.md).

## Creation and provenance

[Creation process record](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas.md) · [Original roster](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/roster-v0.1.md) · [Exact research and creation archive](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md) · [Exact intake, audit and interview preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md) · [Notion dossier](https://app.notion.com/p/3f9550ccf4a781ec9209c5146185ce08?pvs=204).

[Framework source intake](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/roberts-dragonfly-ai-v1.md) · [Supplied design matrix](https://github.com/mkant18/ai-class-persona-project/blob/main/sources/nine-ai-narratives-deep-matrix-supplied-2026-10-14.md). Repository links deliberately cross GitBook spaces; rendered cross-space URLs remain unverified.

## Groups and relationships

[Nine proposed composites](../) · [Institutions, gatekeepers and truth](../../institutions-truth.md). Groups organize review, not collective positions.

## Version, calibration and use history

Initial card, dossier, claims and sources: v0.1, 14 October 2026. No adoption, completed interview, behavioral calibration or substantive round recorded for this persona. Dossier scenario responses are coordinator design hypotheses. Future revisions must preserve v0.1, record exact requested changes/protected commitments, and link the versioned diff and Michael’s adoption decision.

[Design/revision method](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-design.md) · [Research preparation](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/persona-research.md) · [Creation/revision intake](https://github.com/mkant18/ai-class-persona-project/blob/main/prompts/persona-intake.md) · [Targeted interview plan](https://github.com/mkant18/ai-class-persona-project/blob/main/process/revision-2026-10-14-nine-composite-personas/review-interview-plan-v0.1.md).

[Compare lenses](../../compare.md) · [Inside a persona](../../reading-guide.md) · [Library](../../README.md)

~~~~

## personas/reading-guide.md

Before SHA-256: None

After SHA-256: a06d6a203bba90a3355d1ab98c0d90cc48d1c562d490454f595d56971d58f509

### Before

~~~~markdown
[New file]
~~~~

### After

~~~~markdown
# Inside a persona

A persona is a reusable analytical perspective. Its home explains the lens; its card supplies the exact drafting instructions. Neither is Michael’s conclusion or a real person’s endorsement.

> **Status comes first.** Proposed ≠ adopted. A candidate lead is not a dispatch-ready card. A hypothetical scenario response is not a completed interview or observed behavior.

## Four layers, four jobs

| Layer | What it answers | How to read it |
| --- | --- | --- |
| **Dispatch card** | What instructions would the persona receive? | Exact versioned commitments, priorities, red lines, voice and drafting contract. Freeze only after explicit adoption. |
| **Deep dossier** | Why does this lens reason this way? | Influence map, causal model, institutional choices, costs, objections and provisional scenario calibration. |
| **Claim ledger** | What kind of claim is this? | Separates documented speaker positions, designed commitments, inferred extensions and independent academic evidence. Follow claim IDs. |
| **Source register** | What was actually read and what does it support? | Original links, citations, locators, read scope, counterevidence, access limits and version warnings. |

## Read the decision logic

1. **Currency and thesis:** what matters most, and the position it motivates.
2. **Priorities and mechanism:** how values are ranked and how the proposed effect would occur.
3. **Red lines and costs:** what the lens refuses, who benefits and who pays.
4. **Objection and concessions:** the strongest challenge and what the persona accepts about it.
5. **Reversal and unknowns:** what would change the position and what remains unsupported.
6. **Voice and influences:** how it argues and which documented contributions shaped the design.

A disagreement about values differs from a disagreement about empirical effects. Shared sources are not independent corroboration. Do not force disagreement when different priorities support the same practical choice.

## Choose a reading route

**Quick orientation:** [compare the nine composites](compare.md), then open a persona home.

**Substantive review:** home → dossier → claim ledger → source register. Check the evidence behind each claim before relying on it.

**Revision:** preserve the exact baseline, specify requested changes and protected commitments, then produce a versioned diff and targeted calibration. Michael adopts changes explicitly.

**Candidate development:** start with the existing proposal and development gaps in the candidate home. Establish scope, evidence and commitments before creating a card.

**Historical review:** use the [historical placeholders](historical-placeholders/README.md) and original round records. Their existence does not verify secure execution today.

[Browse the library](README.md) · [Compare composites](compare.md)

~~~~

## process/README.md

Before SHA-256: 9dbc966d0c1200a9b4b7064aac3fbd255994d772a37b1bc58e992ababadc6507

After SHA-256: 9e909d5b8f1cc39f2158caf0fdf8823f42f0ac784b6b3388111902b499c6af20

### Before

~~~~markdown
# Process records

Chronological evidence of setup, source intake, persona design, writing, revision, verification and Michael's decisions. Exact inputs and outputs accompany readable records; summaries alone are insufficient.

Existing local records and receipts remain historical evidence. Default workflow saves every new record here for GitBook publication and in Notion. Historical Notion import coverage remains separately tracked; new filing does not depend on importing the entire archive first. Follow `docs/notion-process.md` for ongoing filing and the [import prompt](../prompts/gitbook-notion-import.md) for historical migration; record inaccessible material as pending.

Notion source: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.

~~~~

### After

~~~~markdown
# Process records

Chronological evidence of setup, source intake, persona design, writing, revision, verification and Michael's decisions. Exact inputs and outputs accompany readable records; summaries alone are insufficient.

Existing local records and receipts remain historical evidence. Default workflow saves every new record here for GitBook publication and in Notion. Historical Notion import coverage remains separately tracked; new filing does not depend on importing the entire archive first. Follow `docs/notion-process.md` for ongoing filing and the [import prompt](../prompts/gitbook-notion-import.md) for historical migration; record inaccessible material as pending.

Notion source: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.

## Find the right record

| Looking for | Read |
| --- | --- |
| Current operating instructions | Workflow and methods space; historical records do not override current requirements. |
| How a persona was designed | Persona creation/revision records and their linked exact archives. |
| What happened in a discussion | Frozen round or case records, including failures and Methods. |
| Whether filing completed | Destination-specific receipt: Notion read-back, repository publication and live rendering are separate. |

## Read in two layers

Start with the readable record for purpose, changes, decisions and limitations. Open the exact archive for prompts, outputs and artifact versions. Hashes identify versions; they never substitute for exact contents.

Existing records remain historical evidence. Pending imports and unfinished local work are not published or verified merely because a navigation entry exists.

~~~~

## process/SUMMARY.md

Before SHA-256: dcb3b9c158a78c7ca12ebf2da6206fe5828758da3c72d4a474de88680d18ae3d

After SHA-256: 41684acaf7bb1e81dd04c4b5a8f41bdb94036aeb9ea8d31e153242b103601f79

### Before

~~~~markdown
# Table of contents

* [Process records](README.md)
* [Chamber series setup and broker verification](setup-2026-10-14-chamber-series.md)
  * [Exact setup artifacts](setup-2026-10-14-chamber-series/artifacts-v0.1.md)
  * [Independent filing receipt](setup-2026-10-14-chamber-series-receipt.md)
* [GitBook primary metadata and recurring freshness](revision-2026-10-14-gitbook-primary.md)
* [Repository adoption (Notion source)](https://app.notion.com/p/3f9550ccf4a781848813f2e06ce3ad86)
* [Persona intake revision (Notion source)](https://app.notion.com/p/3f9550ccf4a78177a6abc33e2c60623c)
* [Default Notion and GitBook filing](revision-2026-10-14-dual-process-filing.md)
* [Roberts / Dragonfly AI narratives source intake](source-intake-2026-10-14-roberts-dragonfly-ai.md)
* [Nine proposed composite personas](revision-2026-10-14-nine-composite-personas/README.md)
  * [Review roster](revision-2026-10-14-nine-composite-personas/roster-v0.1.md)
  * [Work and geopolitics exact archive](revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md)
  * [Institutions and truth exact archive](revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md)
  * [Environment, safety and human agency exact archive](revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md)
  * [Intake, audit and review plan exact archive](revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md)
  * [Confirmed filing receipt](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-receipt.md)
  * [Whitespace check clarification](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-whitespace-receipt.md)
* [Four candidate overlooked lenses](revision-2026-10-14-missed-lenses/README.md)
  * [Candidate review overview](revision-2026-10-14-missed-lenses/overview-v0.1.md)
  * [Exact prompt and research archive](revision-2026-10-14-missed-lenses/archive-v0.1.md)
  * [Filing receipt and Michael's later feedback](revision-2026-10-14-missed-lenses/revision-2026-10-14-missed-lenses-receipt.md)
* [Twelve further lens alternatives and diagnostic prompt](revision-2026-10-14-more-missed-lenses/README.md)
  * [Candidate overview](revision-2026-10-14-more-missed-lenses/overview-v0.1.md)
  * [Exact research and new-session prompts](revision-2026-10-14-more-missed-lenses/archive-v0.1.md)
* [Deep persona and group library](revision-2026-10-14-persona-library.md)
* [GitBook persona-library YAML mapping](revision-2026-10-14-gitbook-persona-mapping.md)

~~~~

### After

~~~~markdown
# Table of contents

* [Process records](README.md)
* [Secure execution implementation handoff](setup-2026-10-14-secure-execution-handoff.md)
* [GitBook readability and persona navigation](revision-2026-10-14-gitbook-readability.md)
  * [Exact before/after archive](revision-2026-10-14-gitbook-readability/artifacts-v0.1.md)
  * [Publication and filing receipt](revision-2026-10-14-gitbook-readability-receipt.md)
* [Chamber series setup and broker verification](setup-2026-10-14-chamber-series.md)
  * [Exact setup artifacts](setup-2026-10-14-chamber-series/artifacts-v0.1.md)
  * [Independent filing receipt](setup-2026-10-14-chamber-series-receipt.md)
* [GitBook primary metadata and recurring freshness](revision-2026-10-14-gitbook-primary.md)
* [Repository adoption (Notion source)](https://app.notion.com/p/3f9550ccf4a781848813f2e06ce3ad86)
* [Persona intake revision (Notion source)](https://app.notion.com/p/3f9550ccf4a78177a6abc33e2c60623c)
* [Default Notion and GitBook filing](revision-2026-10-14-dual-process-filing.md)
* [Roberts / Dragonfly AI narratives source intake](source-intake-2026-10-14-roberts-dragonfly-ai.md)
* [Nine proposed composite personas](revision-2026-10-14-nine-composite-personas/README.md)
  * [Review roster](revision-2026-10-14-nine-composite-personas/roster-v0.1.md)
  * [Work and geopolitics exact archive](revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md)
  * [Institutions and truth exact archive](revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md)
  * [Environment, safety and human agency exact archive](revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md)
  * [Intake, audit and review plan exact archive](revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md)
  * [Confirmed filing receipt](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-receipt.md)
  * [Whitespace check clarification](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-whitespace-receipt.md)
* [Four candidate overlooked lenses](revision-2026-10-14-missed-lenses/README.md)
  * [Candidate review overview](revision-2026-10-14-missed-lenses/overview-v0.1.md)
  * [Exact prompt and research archive](revision-2026-10-14-missed-lenses/archive-v0.1.md)
  * [Filing receipt and Michael's later feedback](revision-2026-10-14-missed-lenses/revision-2026-10-14-missed-lenses-receipt.md)
* [Twelve further lens alternatives and diagnostic prompt](revision-2026-10-14-more-missed-lenses/README.md)
  * [Candidate overview](revision-2026-10-14-more-missed-lenses/overview-v0.1.md)
  * [Exact research and new-session prompts](revision-2026-10-14-more-missed-lenses/archive-v0.1.md)
* [Deep persona and group library](revision-2026-10-14-persona-library.md)
* [GitBook persona-library YAML mapping](revision-2026-10-14-gitbook-persona-mapping.md)

~~~~

## prompts/README.md

Before SHA-256: be08bcdce9cbad034a60424653cddf64a28fc0b42e4e56f63820031ca7fae3bc

After SHA-256: f824360e55cdd6ace72409cc08a6cdb2d43b083c0c73f727e4db135a4eaba9a4

### Before

~~~~markdown
Act as coordinator for this project. Read AGENTS.md and docs/chambers.md. New discussions use the chamber series: Michael's public question, frozen adopted roster and evidence, independent justice initial thoughts and clerk notes, chamber memoranda, simultaneous public arguments, sealed reasoned ballots, strict roster majority, one winning author, and separate concurrence/dissent/abstention briefs. Michael retains synthesis and conclusions. Use prompts/chamber-dispatch.md and templates/chamber-case.md; record every exact artifact in Notion and GitBook. Only coordinator accesses tools and filing destinations. Secure mode is blocked on shared-workspace subagents until a verified isolated runner exists. Never quietly substitute an instruction-only trial. No question or adopted roster means prepare the case intake, not fabricated deliberation.

If Michael explicitly requests a historical blind round, use prompts/persona-dispatch.md and templates/round.md: freeze packet and assignment, fresh child per adopted persona, no peer drafts until all finish, separate outputs and Michael's synthesis.

Read docs/notion-process.md and reconcile local pending records. Build each exact dispatch from prompts/persona-dispatch.md, including Methods filing fields. Save the frozen packet and exact prompts before spawning. Complete templates/round.md with actual runtime details, failures, artifact versions, and verification limits. File one stable-ID child under the configured Notion process page and a matching process/<stable-record-id>.md GitBook record. Update process/SUMMARY.md, verify exact contents, publish task-owned files through repository Git Sync, and save independent destination receipts. Use templates/process-document.md for non-round work. If filing fails, preserve exact contents in process/ and report each pending destination separately. Never give personas Notion or GitBook access to satisfy the filing requirement.


~~~~

### After

~~~~markdown
# Prompt library

Reusable coordinator instructions. Choose a prompt by task; fill its inputs and preserve the exact dispatched version in the process record.

| Task | Prompt | Before use |
| --- | --- | --- |
| Coordinate project work | [Coordinator protocol](coordinator.md) | Refresh primary metadata; retain Michael’s ownership of selection and synthesis. |
| Create or revise a persona | [Persona intake](persona-intake.md) | Identify baseline, requested changes and protected commitments. |
| Identify missing perspectives | [Missing-lens diagnostic](missing-lenses-diagnostic-v0.1.md) | Treat additions as proposals, not an adopted roster. |
| Continue that diagnostic in a fresh session | [New-session diagnostic](missing-lenses-new-session-v0.1.md) | Supply the required frozen context. |
| Run an explicitly requested historical blind round | [Fresh persona dispatch](persona-dispatch.md) | Freeze assignment, adopted card and evidence; disclose actual isolation limits. |
| Import historical process records | [Notion import](gitbook-notion-import.md) | Preserve exact exports and record incomplete access. |

New discussions default to the chamber series described in Workflow and methods. Its stage dispatch remains subject to the secure-run capability check; a prompt alone cannot establish isolation.

## Dispatch discipline

Save exact prompts before dispatch and exact outputs after collection. Release only phase-authorized inputs. Personas return their filing handoff in Methods; the coordinator performs destination writes and verifies each independently.

~~~~

## prompts/SUMMARY.md

Before SHA-256: 02ac85026cf03bfb7754dfd25ddc974d74b1b6fef4be588740a162628115bc2c

After SHA-256: 829bf20b8854c33bd6d3e4011314ff6a8c7b3aa1cf3423558df499f81eea4694

### Before

~~~~markdown
# Table of contents

* [coordinator](README.md)
* [Fresh chamber stage dispatch](chamber-dispatch.md)
* [GPT6-Luna prompt — import Notion process archive into GitBook](gitbook-notion-import.md)
* [missing-lenses-diagnostic-v0.1](missing-lenses-diagnostic-v0.1.md)
* [missing-lenses-new-session-v0.1](missing-lenses-new-session-v0.1.md)
* [Fresh persona dispatch template](persona-dispatch.md)
* [Create or revise a persona](persona-intake.md)

~~~~

### After

~~~~markdown
# Table of contents

* [Prompt library](README.md)
* [Coordinator protocol](coordinator.md)
* [Fresh chamber stage dispatch](chamber-dispatch.md)
* [GPT6-Luna prompt — import Notion process archive into GitBook](gitbook-notion-import.md)
* [missing-lenses-diagnostic-v0.1](missing-lenses-diagnostic-v0.1.md)
* [missing-lenses-new-session-v0.1](missing-lenses-new-session-v0.1.md)
* [Fresh persona dispatch template](persona-dispatch.md)
* [Create or revise a persona](persona-intake.md)

~~~~

## rounds/round01/README.md

Before SHA-256: e655ecd35eb3a06e572610581fa34ca3d94af39e6d42d5c5726397c38b4ecc5b

After SHA-256: d182189ea55202535999c9b376a55fd89226e22d82e01867c86f8ccf92e43050

### Before

~~~~markdown
**Position:** AI could reduce or amplify catastrophe here. Shared dependence creates a route for correlated errors; monitoring and staff overrides provide possible safeguards. Sources establish neither outcome. Michael owns the conclusion.

**Mechanism:** Three banks use the same forecasting vendor [S1], which issued an erroneous liquidity forecast [S2]. If all three act on that error, their decisions could compound financial stress; actual bank actions and resulting losses are not in source. A shared alert system could help identify disagreement between forecasts and observed withdrawals [S3]. Staff can override the forecast [S2], creating an opportunity to correct decisions. Whether alerts support effective coordination or recovery is not in source.

**Strongest objection:** Safeguards may fail together. Alert accuracy is unspecified [S3], and permission to override does not establish that staff detect errors or intervene promptly [S2]. Shared alerts could also produce correlated responses; this possibility is not in source.

**Evidence limits:** No withdrawal volumes, forecast direction, bank exposures, response timing, alert performance, or recovery outcomes are supplied. Claims that catastrophe is likely, prevented, or amplified would exceed the evidence.

**Methods:** Supplied inputs: question, temporary resilience persona, and S1–S3. Tools used: none. No other draft was seen.


~~~~

### After

~~~~markdown
# Round 01 — historical synthetic test

> **Historical record.** These drafts test source discipline using temporary personas and synthetic evidence. They do not establish research findings, an adopted roster or enforced isolation.

## Independent outputs

| Perspective | Draft |
| --- | --- |
| Resilience advocate | [Placeholder A](placeholder-a.md) |
| Systemic risk skeptic | [Placeholder B](placeholder-b.md) |

## Preservation and limits

The original outputs remain unchanged. The [former landing-page output](original-landing-output-v0.1.md) is preserved exactly, including its original formatting. This index was added on 14 October 2026 to make both drafts equally visible.

Reported no-tools behavior is a self-report, not a capability-denial audit. Michael owns interpretation and conclusions. Read the original Methods sections for each draft’s stated inputs and limitations.

~~~~

## rounds/round01/SUMMARY.md

Before SHA-256: c060ad989b7fa162ae965cb10cc525c991727b55724014df42de137ef7e49926

After SHA-256: 13d8017917fd35e2dde2bd0d957fde458b4003b0ff4927343236ea2c46e65c9d

### Before

~~~~markdown
# Table of contents

* [placeholder-a](README.md)
* [placeholder-b](placeholder-b.md)

~~~~

### After

~~~~markdown
# Round 01

* [Round overview](README.md)
* [Placeholder A — resilience advocate](placeholder-a.md)
* [Placeholder B — systemic risk skeptic](placeholder-b.md)
* [Original landing-page output](original-landing-output-v0.1.md)

~~~~

## rounds/round01/original-landing-output-v0.1.md

Before SHA-256: None

After SHA-256: e655ecd35eb3a06e572610581fa34ca3d94af39e6d42d5c5726397c38b4ecc5b

### Before

~~~~markdown
[New file]
~~~~

### After

~~~~markdown
**Position:** AI could reduce or amplify catastrophe here. Shared dependence creates a route for correlated errors; monitoring and staff overrides provide possible safeguards. Sources establish neither outcome. Michael owns the conclusion.

**Mechanism:** Three banks use the same forecasting vendor [S1], which issued an erroneous liquidity forecast [S2]. If all three act on that error, their decisions could compound financial stress; actual bank actions and resulting losses are not in source. A shared alert system could help identify disagreement between forecasts and observed withdrawals [S3]. Staff can override the forecast [S2], creating an opportunity to correct decisions. Whether alerts support effective coordination or recovery is not in source.

**Strongest objection:** Safeguards may fail together. Alert accuracy is unspecified [S3], and permission to override does not establish that staff detect errors or intervene promptly [S2]. Shared alerts could also produce correlated responses; this possibility is not in source.

**Evidence limits:** No withdrawal volumes, forecast direction, bank exposures, response timing, alert performance, or recovery outcomes are supplied. Claims that catastrophe is likely, prevented, or amplified would exceed the evidence.

**Methods:** Supplied inputs: question, temporary resilience persona, and S1–S3. Tools used: none. No other draft was seen.


~~~~

## rounds/round02/README.md

Before SHA-256: e9388619bf14937d8c8e0426403977979a9d4d2cb09cf9644886514e742e49cd

After SHA-256: 64c50f093836f4020f32b7dec74dd479cedf7ebab16ff0b25492252c80acda10

### Before

~~~~markdown
**Position:** Firms could use this service as a supervised aid for organizing crisis demand. The packet supports staff review of every proposed priority; it does not establish that firms should depend on the service for crisis management. Michael owns the conclusion. [T1–T3]

**Mechanism:** Grouping requests by stated deadline could give reviewers a shared queue and help coordinate attention to urgent requests. That benefit is an inference from the described workflow, not a measured result. [T2] Improved monitoring, recovery, or client outcomes are not in source.

**Strongest objection:** Stated deadlines may be incomplete or may fail to capture substantive urgency. Whether either problem occurs here is not in source. Staff review provides a point for correcting proposed priorities, but its effectiveness is unknown because staffing and accuracy data are absent. [T2–T3] Reviewing every proposal could also consume scarce staff time; that burden is not in source.

**Evidence limits:** This is a hypothetical involving two firms after a regional bank failure. No accuracy, staffing, client outcome, or cost data supports a finding that the service manages crisis demand successfully. [T1, T3]

**Methods:** Supplied inputs: packet T1–T3, question, and temporary resilience advocate persona. Tools used: none. No other draft or prior round was seen.


~~~~

### After

~~~~markdown
# Round 02 — historical synthetic test

> **Historical record.** These drafts test source discipline using temporary personas and synthetic evidence. They do not establish research findings, an adopted roster or enforced isolation.

## Independent outputs

| Perspective | Draft |
| --- | --- |
| Resilience advocate | [Placeholder A](placeholder-a.md) |
| Systemic risk skeptic | [Placeholder B](placeholder-b.md) |

## Preservation and limits

The original outputs remain unchanged. The [former landing-page output](original-landing-output-v0.1.md) is preserved exactly, including its original formatting. This index was added on 14 October 2026 to make both drafts equally visible.

Reported no-tools behavior is a self-report, not a capability-denial audit. Michael owns interpretation and conclusions. Read the original Methods sections for each draft’s stated inputs and limitations.

~~~~

## rounds/round02/SUMMARY.md

Before SHA-256: c060ad989b7fa162ae965cb10cc525c991727b55724014df42de137ef7e49926

After SHA-256: 5e005a13fc2333f55642d9db0cbb065a9562183a24d591dc08b31483100bc2a5

### Before

~~~~markdown
# Table of contents

* [placeholder-a](README.md)
* [placeholder-b](placeholder-b.md)

~~~~

### After

~~~~markdown
# Round 02

* [Round overview](README.md)
* [Placeholder A — resilience advocate](placeholder-a.md)
* [Placeholder B — systemic risk skeptic](placeholder-b.md)
* [Original landing-page output](original-landing-output-v0.1.md)

~~~~

## rounds/round02/original-landing-output-v0.1.md

Before SHA-256: None

After SHA-256: e9388619bf14937d8c8e0426403977979a9d4d2cb09cf9644886514e742e49cd

### Before

~~~~markdown
[New file]
~~~~

### After

~~~~markdown
**Position:** Firms could use this service as a supervised aid for organizing crisis demand. The packet supports staff review of every proposed priority; it does not establish that firms should depend on the service for crisis management. Michael owns the conclusion. [T1–T3]

**Mechanism:** Grouping requests by stated deadline could give reviewers a shared queue and help coordinate attention to urgent requests. That benefit is an inference from the described workflow, not a measured result. [T2] Improved monitoring, recovery, or client outcomes are not in source.

**Strongest objection:** Stated deadlines may be incomplete or may fail to capture substantive urgency. Whether either problem occurs here is not in source. Staff review provides a point for correcting proposed priorities, but its effectiveness is unknown because staffing and accuracy data are absent. [T2–T3] Reviewing every proposal could also consume scarce staff time; that burden is not in source.

**Evidence limits:** This is a hypothetical involving two firms after a regional bank failure. No accuracy, staffing, client outcome, or cost data supports a finding that the service manages crisis demand successfully. [T1, T3]

**Methods:** Supplied inputs: packet T1–T3, question, and temporary resilience advocate persona. Tools used: none. No other draft or prior round was seen.


~~~~

## sources/README.md

Before SHA-256: 571e8d43accb63b23664f4ebdfe947ba5533464a27d272563f4bb13dee3de383

After SHA-256: 51ca2cb7d0e14dccc818bd1afe3fcf231b3064994875d4fa4bd23ec4315fa9c0

### Before

~~~~markdown
# Sources

No substantive research corpus has been ingested. Historical project design pages are in the Notion process folder. Tests use synthetic source packets and are not research findings. Second Chair is not available in this project.


~~~~

### After

~~~~markdown
# Sources and provenance

Start with attribution and read scope before using a source to support a persona or manuscript claim.

| Reference | What it supplies | Boundary |
| --- | --- | --- |
| [Roberts / Dragonfly source intake](roberts-dragonfly-ai-v1.md) | Framework attribution, search log, original-source register and evidence limits. | Scoped research preparation; not an adopted persona or validated taxonomy. |
| [Supplied nine-narrative matrix](nine-ai-narratives-deep-matrix-supplied-2026-10-14.md) | User-supplied design compilation and extensions. | Secondary synthesis; distinguish compiler additions from documented Roberts positions. |
| [Source manifest](manifest.md) | Earlier source-availability note. | Historical note; its no-corpus statement predates the source intake listed above. |

## Persona-specific evidence

Each composite’s source register lives beside its card, dossier and claim ledger in the Persona library. Candidate homes retain bounded source cards and development gaps. Follow source IDs, locators, read scopes and counterevidence; an unread book or abstract is not full-text evidence.

## Evidence discipline

Keep documented speaker positions, designed commitments, inferred extensions and independent academic evidence distinct. Framework attribution does not prove a policy choice. Persona arguments are not empirical findings. Synthetic packets in historical tests are hypothetical evidence.

No new research or source re-verification was performed for this navigation update. Existing access limits remain authoritative; Second Chair availability has not been newly verified.

~~~~

## sources/SUMMARY.md

Before SHA-256: 5adf2f372358ac6c031d654d3f0e8a0c3b73fd2820cf4cbf5126cb66e586b3a7

After SHA-256: 029c1adc1420274a006284a3c48b18ce77b5d6254724a08cb7d2bea43bb2d1bb

### Before

~~~~markdown
# Table of contents

* [Sources](README.md)
* [Nine AI Narratives: A Deep Matrix](nine-ai-narratives-deep-matrix-supplied-2026-10-14.md)
* [Anthea Roberts / Dragonfly Thinking: AI narratives and compound vision — source intake v1](roberts-dragonfly-ai-v1.md)

~~~~

### After

~~~~markdown
# Table of contents

* [Sources](README.md)
* [Historical source-availability note](manifest.md)
* [Nine AI Narratives: A Deep Matrix](nine-ai-narratives-deep-matrix-supplied-2026-10-14.md)
* [Anthea Roberts / Dragonfly Thinking: AI narratives and compound vision — source intake v1](roberts-dragonfly-ai-v1.md)

~~~~

## templates/README.md

Before SHA-256: a59ad6002661b2c3d71fca5f5d6b87aca3c45ca9ddf1565ae596147a6aa10c45

After SHA-256: 07fe3d660c8c551489688763ef4b8b4d5d08e8e8573bbf7deb2af7ec11ed9b22

### Before

~~~~markdown
# [Stable record ID] — [Title]

Date and timezone:
Kind: setup / revision / source intake / verification / decision
Status: sync pending / synced
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL:
Last verified sync:
Repository and base commit:
Request and scope:
Changes and rationale:
Decisions by Michael versus proposals:

## Exact inputs and artifacts

For each input, prompt, output, or changed file: path or source ID, version/SHA-256, purpose, and full exact content in a fenced block or verified linked child/attachment. Include the manifest when split across pages. Label summaries explicitly; they do not substitute for exact contents.

## Verification

Checks performed and actual results:
Inherited evidence versus current checks:
Runtime restrictions configured versus observed:
Limitations, failures, and redactions:

## Filing recovery

Write/read-back result:
Pending items and next action:

## GitBook filing

GitBook record path (process/<stable-record-id>.md):
Notion sync: pending / verified
GitBook repository publication: pending / published
Publication commit and remote branch:
Exact archive paths and SHA-256 manifest:
Navigation entry in process/SUMMARY.md:
Live GitBook verification: pending / verified / unavailable
Verified site URL and check date (if available):
Destination-specific failures and recovery action:

Record content and artifact versions are frozen separately from filing receipts; do not embed the record inside itself. Receipts reference the frozen record and publication commit without recursive re-archiving.

~~~~

### After

~~~~markdown
# Record templates

Blank structures for reproducible work. Copy the appropriate template into a versioned artifact; keep the original template reusable.

| Work | Template | What it captures |
| --- | --- | --- |
| Setup, revision, verification or decision | [Process document](process-document.md) | Scope, exact artifacts, checks, limitations and independent filing statuses. |
| Historical blind discussion | [Round record](round.md) | Frozen inputs, exact prompts and outputs, runtime observations and Methods. |

## Persona development

Persona development follows the intake and design workflow in Workflow and methods. A complete package needs an intake, deep dossier, claim ledger, bounded source register and targeted interview record. Templates record work; filling one does not establish adoption or verified calibration.

## Filing checklist

Allocate a stable ID. Preserve exact contents and prior versions. Record Michael’s decisions separately from coordinator proposals. Track Notion read-back, repository publication and rendered GitBook verification separately; retain pending recovery actions.

~~~~

## templates/SUMMARY.md

Before SHA-256: 16fc57c3f55c6995f7bcece023d9c24502d7c24bfa90cfca39fa3dc1228d226d

After SHA-256: e2dd5fa8c5542d28c8d6da11511efbcb8acf4b7183fbdb4670c1fb854e26d75b

### Before

~~~~markdown
# Table of contents

* [\[Stable record ID\] — \[Title\]](README.md)
* [Round record](round.md)
* [Chamber case record](chamber-case.md)

~~~~

### After

~~~~markdown
# Table of contents

* [Record templates](README.md)
* [Process document template](process-document.md)
* [Round record](round.md)
* [Chamber case record](chamber-case.md)

~~~~

## writing/README.md

Before SHA-256: ce288d267051996f96938a6ae22d05293573d6f0c70604426b4bb04c27254a61

After SHA-256: 701a2a33308d0cd2a2d5a800f185785062d881eb062340b970d09b082cceb1d9

### Before

~~~~markdown
# Plans, drafts and revisions

No manuscript imported yet. Michael owns synthesis and conclusions.

Save actual planning documents, outlines and manuscript drafts here when supplied or requested. Use dated/versioned filenames; preserve prior versions. Each version states purpose, source/round references, authorship, draft/adoption status, changes, and unresolved claims. Log exact content and revision decisions in the process archive.

Methods and process history belong in Writing and creation process. Independent persona drafts remain in their original discussion rounds.

~~~~

### After

~~~~markdown
# Plans, drafts and revisions

> **Current state:** no manuscript imported. Michael owns synthesis and conclusions.

## Organize the writing

| Stage | Save here | Include |
| --- | --- | --- |
| Planning | Dated project plans | Question, hypothesis, intended deliverable and unresolved choices. |
| Outline | Versioned argument structures | Source and round references; Michael’s decisions about the argument. |
| Manuscript | Drafts and revisions | Authorship, status, changes from the prior version and unresolved claims. |

Preserve prior versions with dated or versioned filenames. Record exact contents and revision decisions in Process records. Methods belong in Workflow and methods; independent persona drafts remain in their original rounds.

~~~~
