# Trim note: power-critics, memo-v1 to memo-v2 (Brief B, Claude Sonnet editor, 10 Dec 2026)

Words (`wc -w`, whole file): v1 1138, v2 800 (target 780-790 not reached; cap met exactly, no margin). Gate: `gate-v2.txt`, exit 0, 5 of 5 checks ok (4 links, no problems).

## Structure
- Part (7) is a standalone `## (7) Difference from our earlier memos` heading (glued in the original; v1 already had it separate, v2 keeps it separate).
- H2 order is exactly (1) to (7), then Citations, then Methods. Title line and header paragraph unchanged.

## Cuts by category (example of each)
- Doubled disclosures: Methods "Not established: privilege rulings on third-party AI, ... AI causation in recruiting data" reduced to "Also not established: Arizona/Utah reforms." (the other two are already stated in parts (4) and (5)). "Assumptions: branch, worlds, map and evidence sheet as supplied;" removed.
- Stage-setting: part (1) "now on privilege-safe infrastructure rather than vendor endpoints" cut to "lawyer review"; part (5) "verification needs depend on task and jurisdiction" removed.
- Citations descriptions: dates, authors' full list, journal cite and the 403 explanation removed from table rows (link text, link and mark kept; the 403 explanation is in part (5)). Header "Status (per receipt-v1.json)" shortened to "Status (receipt-v1.json)".
- Methods boilerplate: "from the repository root", "with per-ref errors recorded in the receipt", "see sourcing-note.md", "Resolver steps:" label, and the skill-agents sentence removed.
- Sentence-level padding: e.g. "firms pass infrastructure costs to clients; small clients pay similar rates with weaker bargaining power" became "firms pass costs to clients; small clients bargain weakly"; "(state-surveillance scrutiny alongside corporate gatekeeping)" removed after C105.
- Part (7) compressed: lead-in rewritten as a list of three differences; quote 2 shortened to its verbatim tail, "a tier that cannot afford private models at all"; "So custodianship ... were already in those memos" shortened.

## Sentences removed entirely (quoted from v1)
- Part (1): "; the market splits on infrastructure access instead" and "now on privilege-safe infrastructure rather than vendor endpoints".
- "E3 is not relied on here; it has no URL in the evidence sheet."
- "E8 is listed as packet evidence; this memo makes no factual claim from it." and the E8 Citations row (TechCrunch, Crosby launch). Gate still passes with 4 links. E8 stays named in the header paragraph ("Packet evidence: E1, E2, E4, E8"), which I left untouched.
- "The Claude Code agents, hooks and tools named in the skill are not available here; we did the same steps ourselves."
- "Assumptions: branch, worlds, map and evidence sheet as supplied;" (clause).
- Part (3): ", hiding the harm".
- "verification needs depend on task and jurisdiction." in part (5).

## Goal-1 items
All survived: every Citations link and status mark (E1 unverified, E1-secondary, E2, E4 verified; match receipt, gate ok); each "not established" and "our inference"/"Our inference, not sourced"; "designed commitment of this composite card" labels for C105 and C106; each corrected statement in part (7) (the three exact quotes, the split, the loss-axis point, the non-client point, the "our framing" line); assume-the-ruling frame; "The professional duty stays with licensed lawyers."; receipt sha256 and resolver line; Claude Sonnet editor sentence; post-hoc disclosure; designed-composite line.

Wording points where the cut touched a goal-1 item (for Michael to check):
- Part (7), second quote: v1 quoted "may concentrate AI use in large firms and in-house departments, leaving a tier that cannot afford private models at all". v2 writes: a privilege rule may leave "a tier that cannot afford private models at all". The quoted part is verbatim; "may leave" is my paraphrase of "may concentrate ..., leaving". Restoring the full quote costs about 14 words (v2 would be 814).
- Part (7) "(not in earlier 3b)" replaces "which the earlier 3b sections did not say".
- Part (4) "verified in the receipt" became "verified"; the mark is in Citations.
- The Methods "Not established" list lost two items that remain in the body (privilege rulings, AI causation).
- Header still names E8 although there is no E8 row or claim any more.

## For Michael to decide
- Accept dropping the E8 row and the E3 line, or restore them (about 25 words; v2 would be over 800).
- Accept the "may leave" paraphrase before the shortened quote, or restore the full quote.
- Whether the header paragraph should stop naming E8.
