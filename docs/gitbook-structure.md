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
