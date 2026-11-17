# revision-2026-11-17-ci-removal — Remove GitHub Actions CI workflow

Date and timezone: 2026-11-17, America/New_York.
Kind: revision / decision.
Status: frozen content; destination receipt separate.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48
Notion child URL:
Last verified sync:
Repository and base commit: mkant18/ai-class-persona-project, base 30f529d8a5ea6cd112d0542f74a0f47627fb7797 (post-removal HEAD); removal commit 74035fa82b9f4319a0a4ea3023e5f75fc974ff17 (2026-11-17 16:17:09 -0500).
Request and scope: record the project decision to keep CI intentionally off. Document the GitHub Actions workflow `.github/workflows/chamber-protocol.yml` that was deleted in commit 74035fa, why it was removed, and what replaces it locally.
Changes and rationale: the workflow ran the unit test suite on every push to main/master and every pull request. This is a research project, not a software product, and Michael decided no CI is desired on this repository. Verification remains a local, operator-run activity.
Decisions by Michael versus proposals: removing CI and keeping it off is Michael's decision, not a proposal.

## Exact inputs and artifacts

Removed artifact, exact content (fetched with `git show 74035fa~1:.github/workflows/chamber-protocol.yml`; SHA-256 a02253126f327a4c7f105f876163d0d8becc15dfed5f3d95ed38d8ca1c932457):

```yaml
name: Chamber protocol tests

on:
  push:
    branches: [main, master]
  pull_request:

jobs:
  unit-tests:
    runs-on: ubuntu-latest
    env:
      CHAMBER_SKIP_DOCKER: "1"
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Run protocol unit tests
        run: python -m unittest discover -s tests -v
```

Purpose of the removed workflow: run the stdlib `unittest` suite on GitHub-hosted runners (ubuntu-latest, Python 3.12) with `CHAMBER_SKIP_DOCKER=1`, triggered by pushes to main/master and all pull requests.

Changed files in removal commit 74035fa82b9f4319a0a4ea3023e5f75fc974ff17: `.github/workflows/chamber-protocol.yml` deleted only (19 lines). No replacement CI configuration was added; `.github/workflows/` no longer exists.

Replacement: local verification by the operator from the repository root with

```
CHAMBER_SKIP_DOCKER=1 python -m unittest discover -s tests -v
```

The `CHAMBER_SKIP_DOCKER=1` setting is honored when the Docker engine is down; when Docker is available, Docker integration tests run unless skipped.

## Verification

Checks performed and actual results: `git show 74035fa --stat` confirms the deletion of `.github/workflows/chamber-protocol.yml` only. `git show 74035fa~1:.github/workflows/chamber-protocol.yml` reproduced the exact content above; SHA-256 a02253126f327a4c7f105f876163d0d8becc15dfed5f3d95ed38d8ca1c932457. Working tree at base 30f529d8a5ea6cd112d0542f74a0f47627fb7797 contains no `.github/workflows/` directory.
Inherited evidence versus current checks: prior CI runs on GitHub Actions, if any, are historical only; no CI checks are current or expected on this project.
Runtime restrictions configured versus observed: no runtime change; the removal affects repository automation only. No credentials, providers or isolation settings were touched.
Limitations, failures, and redactions: none.

## Filing recovery

Write/read-back result: Notion deferred per Michael's instruction on 2026-11-17 ("forget Notion for now"); the GitBook-backed repository is the journal of record for this batch. No Notion child created; exact record content remains frozen here and in the repository.
Pending items and next action: if Notion filing resumes, create the Notion child under the established process page, read it back and record the page URL and verification date.

## GitBook filing

GitBook record path (process/revision-2026-11-17-ci-removal.md): this file.
Notion sync: deferred (Michael, 2026-11-17)
GitBook repository publication: published (commit a73f3a5 on branch main)
Publication commit and remote branch: a73f3a55a6b7de2c3c1b25c5998ef243e0e24fc9 on main; GitBook checks "GitBook (./docs)" and "GitBook (./process)" both report success on that commit.
Exact archive paths and SHA-256 manifest: removed workflow content preserved verbatim in this record (SHA-256 a02253126f327a4c7f105f876163d0d8becc15dfed5f3d95ed38d8ca1c932457).
Navigation entry in process/SUMMARY.md: present.
Live GitBook verification: unavailable; the rendered reader redirects to the GitBook administration app from this environment.
Verified site URL and check date (if available):
Destination-specific failures and recovery action: none for GitBook; destination receipt at process/revision-2026-11-17-ci-removal-receipt.json.

Record content and artifact versions are frozen separately from filing receipts; do not embed the record inside itself. Receipts reference the frozen record and publication commit without recursive re-archiving.
