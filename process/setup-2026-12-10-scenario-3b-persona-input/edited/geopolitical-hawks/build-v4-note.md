# Build note v4 — geopolitical-hawks (memo-v4-base.md)

Builder: Claude Sonnet, editor only. Start text: memo-v1.md. No length limit applied. Written files: memo-v4-base.md, gate-v4-base.txt, this note. Script: scratchpad build_hawks_v4.py (exact string replacements; each asserted to match once).

## (a) Fix list (sourcing-v4-note.md section c)
All 13 applied.
1. C2: "Our inference:" added before "the ruling does not shift loss ..." (part 1). Applied.
2. C7: "305 reporting offices/firms (E5)". Applied.
3. C10: "a copy hosted by LawNext, byte-identical to the ABA-hosted file as archived by the Internet Archive". Applied.
4. C11: new text with the direct quotation. The note says the informed-consent quote is "joined with 'this opinion says'"; I wrote: `because many of today's self-learning GAI tools "are designed ... of a client," this opinion says, "a client's informed consent is required ..."`. The join wording is my reading of that instruction; it reads stiffly, a polish step may smooth it.
5. C14: applied as written.
6. C15/C16/C17: applied as written (includes the sentence "the editor checked these quotations ..." exactly as the fix list gives it; it sits in part 5 body, not in Methods).
7. C18: applied.
8. C19: applied.
9. C20: "rests in part on". Applied.
10. C23: the fix offers two forms. I used the second: quotation ends after "question" with the period outside the marks (`question".`). The first form would need words from the supplement that the memo does not carry.
11. C24: applied.
12. C25: applied.
13. Methods: receipt hash f9ab955a...627a (= receipt_sha256 in receipt-v4.json); timestamp 2026-12-10T22:42:01Z; reading-limits sentence replaced as given. I also changed "Semantic Scholar 429 on the five link-verified references" to "for E1, E4, E8 and H1" because receipt-v4 shows E5 answered on Semantic Scholar and E2 on all; this follows the receipt, not a fix-list line. "Claude Sonnet editor, 10 Dec 2026" NOT kept (see c; the task's rule 4 and Michael's decision 6 override the fix list's "keep" instruction).

## (b) Structure moves
Headings only, text unchanged: (1) "Work, check, loss" -> "Map placement"; (4) "Junior hiring and training" -> "Juniors"; (5) "Existing rules bearing on the branch" -> "Professional-responsibility and privilege rules via the resolver route"; (6) "Signpost and falsifier" -> "Signpost by 2030, and what would show us wrong"; (7) "Difference from earlier memos" -> "Difference from our earlier memos". Part 5 keeps its two paragraphs.

## (c) Methods changes
Removed: "- Sourcing and claim audit by a Claude Sonnet editor, 10 Dec 2026, on Michael's instruction; persona argument unchanged; see sourcing-note.md."
Removed from the Resolver steps bullet: "the editor also read E1, E4, E5 and H1 (pp. 1, 6, 7, 9) and compared them to the memo; see sourcing-note.md." (replaced by the fix-13 reading-limits sentence).
Kept: ARS protocol line, resolver steps, Assumptions, Gaps, Tools (original run), post-hoc Disclosure. The sentence that the skill's Claude Code agents, hooks and tools were not available is in neither v1 nor the original, so not added. No editor, model, OpenRouter, polish or deslop sentence added.

## (d) Persona-specific decisions
None apply to geopolitical-hawks (no power-critics, displaced or disruptors rule).

## (e) Restored vs v3 (present in v4-base, cut in v3)
- Part 1: "The ruling does not shift loss to new third parties — firm, cover and client still bear it" (v3: "shifts capacity, not loss"); "who can lawfully hold privileged work on a machine at all".
- Part 2: "Our inference throughout this part; no outside source read states any step ..."; "private inference becomes a capacity good: hardware, engineering, expertise"; "control of compute, models and expertise shapes dependency and bargaining power"; "Incentives: vendors sell privilege-safe deployments; clouds capture the segment; states may treat legal infrastructure as sovereignty-critical (not established; no source read on any state's position). Who pays: firm capital funds stacks; costs pass to clients; small firms pay per-matter access or withdraw. Verification tooling becomes capacity-constrained because it must run inside the private boundary."
- Part 3: "It is a market-splitting shock"; "cheap checking presupposes access to it".
- Part 4: "If privileged matters concentrate in a few private-stack firms, junior training in that work concentrates too"; full NALP wording (total offer volume, total lateral hiring, "NALP's page does not draw that conclusion").
- Part 5: the Opinion 512 informed-consent quote; the e-discovery "privileged" clause ("its only use of "privileged" is about segregating privileged documents in e-discovery"); the Heppner "lawyer's agent" quote; the "written privacy policy to which users of Claude consent" quote; "(privilege versus work product, waiver standard)"; "A real ruling exists but is narrower than the one we assume".
- Part 6: label "Signpost by 2030:" wording and "then no dependency node forms."
- Part 7: "Here we assume it, as instructed."; "What we add now is ..."; "Earlier memos did not apply..." (now the corrected pass-2 sentence).
- Methods: Assumptions, Gaps, Tools (original run) bullets; resolver list; "Isolation is claimed as process, not enforced by the harness."
- Citations: descriptions restored to the fuller v1 form; column header "Status (per resolver receipt)".

## (f) Checker output
urls ok; ids ok; labels ok ("our inference" 5 -> 6 via fix 1). LOST quoted strings: the Heppner "lawyer's agent" quote (old form ended with period inside the marks and lacked "Had counsel directed Heppner" and the tail: fix 7), the "reserves the right ... 'third parties.'" quote (now "...'third parties,' including ..." : fix 8), "the written privacy policy to which users of Claude consent" (now inside the longer fix-8 quotation). LOST numbers: 0, 04, 05, 55, 20 (timestamp 20:55:10 -> 22:42:01: fix 13), 1097995, 143, 2106, 4383, 47238, 87, 93 (old receipt hash be47...: fix 13), 9 (page 9 dropped from reading limits: fix 6/13). The checker's "HARD CHECKS FAIL (4)" is the four items above (quoted strings, numbers, headings, Citations table); every one is expected or fix-list driven. Citations differences: E1 and H1 rows per sourcing note.

## (g) Gate
exit 0 (gate-v4-base.txt). No failed attempt.

## (h) Michael must decide
1. E2 and E8 Citations rows: the memo body names neither. Kept per instruction (v1 scope); drop if "a source with no claim is padding" governs.
2. Whether Heppner (H1, editor-added, not on the evidence sheet) stays. Kept (v1 scope).
3. Whether to mention that post-Heppner trial courts diverge (dossier S2). Not added.
4. The fix-4 join ("this opinion says") and fix-10 quote ending are my minimal choices; both are open to a different wording.
5. Fix 6 puts "the editor checked these quotations" in the body of part 5, which conflicts with the no-editor-sentences rule for Methods; applied because the fix list gives it verbatim. Consider moving or removing it.
6. The sourcing note's "Keep 'Claude Sonnet editor, 10 Dec 2026'" was not followed (decision 6).
