# Source reconciliation audit

Date: 2026-11-24, America/New_York. Read-only source and provenance audit at `main` commit `1078af3e3be43ba668ad8377dcc89532161a7950`. This report is the reviewer's only repository edit. The parent owns index changes and publication; recommendations below are not receipts that those actions already occurred.

## Conclusion

No active application source was found missing from main in the audited areas. The remaining local differences consist of tool-cache ignore rules, generated SkillOpt staging state, and a historical integration diff whose functional changes are already incorporated. Keeping private generated staging local while publishing the ignore policy and historical diff satisfies source reconciliation without adopting SkillOpt suggestions or removing local files.

The proposed removal of only `.skillopt-sleep/staging/.latest` from Git's index is appropriate. It preserves the live pointer bytes and local filesystem behavior while ending repeated dirty-tree changes caused by this machine-generated pointer. Leave all 313 other currently tracked staging artifacts intact. The original 314 tracked staging paths include the pointer itself.

## Observed inventory and provenance

| Area | Evidence | Classification |
| --- | --- | --- |
| Registered worktrees/branches | One registered worktree, main; `git log --all --not main` returned no commits | All currently referenced branch history is reachable from main |
| `.worktrees/` | Directory exists with zero children and zero files; currently excluded by `.git/info/exclude` | Empty local checkout container, no unmerged source |
| Historical visualization checkout | `M:/Coding_Projects/ai_ap_outcomes_visualization` does not exist | No remaining source at the previously recorded path |
| `.skillopt-sleep/` | 411 files, 4,511,121 bytes; 314 currently tracked paths | Historical tracked tool artifacts plus newer machine-local staging |
| New SkillOpt staging | 97 untracked files in 23 dated directories, 1,109,045 bytes | Generated local evaluation state; exclude from new publication |
| Graph outputs | `graphify-out/graph.html`, `graph.json`, `GRAPH_REPORT.md` already tracked | Retained published outputs |
| Graph tool state | 2,775 cache files and three `.graphify_*` marker files | Ignore generated cache and host markers |
| Integration diff | One untracked file, 673 bytes | Safe historical provenance evidence; not an unapplied implementation |

The 97 new staging files comprise 18 diagnostics, 23 evidence logs, 18 manifests, 18 JSON reports, 18 Markdown reports and two proposed skills. The evidence logs contain 583 structured records, including session identifiers, prompt excerpts, raw model responses and local paths. No transcript or secret content is reproduced in this report. Eighteen emitted adoption fields are false. Two manifests have an internal `accepted=true` gate result; that is not owner adoption. No SkillOpt run, status command or adoption was performed.

The installed SkillOpt description identifies these directories as generated proposals and separates staging from explicit adoption. A search of active `scripts/`, `tests/` and `prototype/` source found no references to `.skillopt-sleep`. Engine implementation was not located at the named `M:/Coding_Projects/SkillOpt` path, and local engine behavior was not executed. The proposed bookkeeping does not change any filesystem bytes on which that engine could depend.

`process/revision-2026-11-19-worktree-integration.md` records the approved integration and 73/73 source-byte verification. Commit `3905e4809dfab97b45605ce4a9ee5be2653fae41` imported specialist and visualization work. The remaining `visualization-uncarried-edits.diff` adds only the prototype/Reticle ignore rules and the prototype process-navigation link; these changes already exist in main. Preserve the diff as evidence, without applying it again.

Diff SHA-256: `007e0b00d248366fad033dff906d56e2607e10ed304523d7fb13cd4ec12ff14e`.

## Exact recommended bookkeeping

1. Preserve and publish the existing `.gitignore` additions: `graphify-out/cache/`, `graphify-out/.graphify_*`, and `.pytest_cache/`.
2. Add `/.skillopt-sleep/staging/` and `/.worktrees/` to `.gitignore`. The narrow staging rule leaves any future configuration outside staging visible. Ignore rules do not stop tracking already tracked historical files.
3. Run only `git rm --cached -- .skillopt-sleep/staging/.latest` for the mutable pointer. Do not use filesystem deletion, broad index removal, reset, history rewriting or assume-unchanged/skip-worktree flags.
4. Publish the 673-byte historical diff and this provenance report. Do not stage new SkillOpt reports, raw evidence, proposed skills or machine-local caches.
5. Verify the pointer still exists with the same hash, its target directory still exists, 313 historical staging files remain tracked, and no active source difference remains before the parent commits/pushes.

Pointer before bookkeeping: 16 bytes, SHA-256 `b40ae44de598eb2d3157653a8f4852d4cdd73e00eac7d9e23b3ba22a0f9316a3`; target `20261121-134737` exists. The committed pointer currently names `20261104-032753`.

## Functional implications

`git rm --cached` removes only index tracking on this checkout; it leaves the modified local pointer and all staging directories intact. Thus local tooling continues to see exactly the same file and target. A future clone or checkout of the resulting commit will no longer receive a machine-specific latest pointer; this is appropriate because new generated staging directories are intentionally local. Existing pointer versions remain recoverable from Git history.

This is preferable to leaving a known machine-state pointer dirty or committing a pointer to an intentionally unpublished local directory. It does not adopt proposals, change runtime code, erase prior artifacts or remove previously published historical logs. No further user approval is needed for the parent's authorized, reversible index-only reconciliation. Application tests are not needed for index-only bookkeeping; the byte, tracked-path and clean-source checks above are the relevant acceptance evidence.
