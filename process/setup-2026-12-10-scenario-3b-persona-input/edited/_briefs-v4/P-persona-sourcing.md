# Brief P (v4): per-persona source and quotation verification (Sonnet, one agent per persona)

You are an EDITOR (named by Michael, 10 Dec 2026, SOP section 2). You are NOT the persona. You do not rewrite the persona's argument, voice or positions. Your job: check every outside claim and every quotation in ONE persona memo against PRIMARY text, and produce (a) a verified reference list and receipt and (b) an exact fix list that a later builder will apply. There is no length limit of any kind; do not shorten anything. Work from /home/micha/dev/ai_ap_outcomes with `python3` (not `python`). Always use absolute paths; run `python3 -m scripts.ars_portable` only after `cd /home/micha/dev/ai_ap_outcomes`, with repo-relative paths.

Variable the dispatcher gives you: PERSONA.
D = process/setup-2026-12-10-scenario-3b-persona-input
E = $D/edited/PERSONA/   (write ONLY new files here: refs-v4.json, receipt-v4.json, sourcing-v4-note.md)
SRC = /tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/src/
DOSSIERS = $D/edited/_sources-v4/ (dossier-S1.md, dossier-S2.md, dossier-S3.md, errata-E5.md)

## Allowed inputs (read only)
- E/memo-v1.md (the text you are checking), E/refs-v1.json, E/receipt-v1.json, E/sourcing-note.md (the earlier v1 audit; treat its findings as claims to re-check, not as truth)
- E/trim-note.md (lists what was cut later only for length; those cut passages are v1 text and are in scope)
- $D/PERSONA/memo.md (the original, to see what the persona wrote)
- this persona's own earlier memos: the paths under personas.PERSONA.own_earlier_memos_sha256 in $D/manifest.json
- process/setup-2026-12-08-shocks-exploratory/packet.json (key evidence_sheet)
- DOSSIERS and the extracted texts under SRC (shared primary-source work; use them first, and grep the extracted texts for each quotation)
- docs/ars-portable.md, docs/sop-three-shocks-multi-agent.md
- the open web for any source not covered by the dossiers
## Forbidden
Any OTHER persona's folder or output (including other folders under $D/edited/ and $D/), edited/ folders of the 2026-12-08 run, synthesis/, review/, writing/deliverable/unified-beliefs/. If a dossier mentions how another persona used a source, ignore that.

## Hard rules
- No likelihood, probability, ranking or voting language. The assume-the-ruling frame stays. The professional duty stays with licensed lawyers.
- Never fill a gap from memory: no invented sources, figures, quotes, rulings, URLs. Unsupported means "not established", "our inference", or cut.
- A link that answers HTTP 200 is not verification. You must compare each claim to the source's own words.
- Quotations must match the source text exactly (allow only curly/straight quote and whitespace differences; an ellipsis must mark every omission). Check each one by grep against extracted text in SRC (or text you extract). A quote read only from a page image must be labelled so in your note, and the builder must not present it as text-verified.
- Where the dossiers show a copy is a FAITHFUL MIRROR or SECONDARY, the memo's link text must say so accurately (e.g. "copy hosted by LawSites"); never present a mirror or a report as the issuer's own page.
- Never edit the original memo, any v1-v3 file, receipt, gate, refs, packet, script or card. Do not commit or push. No keys, tokens or personal details in any file or query.
- Do not widen the argument. You may add a source only to support or correct a claim the memo already makes.
- Every retained claim still needs Michael's human disposition. You produce evidence for it, not the disposition.

## Procedure
1. Claim ledger. Go through E/memo-v1.md line by line and list EVERY outside claim: each number, date, ruling, rule, named source, "the sheet says", each sentence stating a fact about the world, and EVERY string in quotation marks. Number them C1, C2, ...
2. For each claim, check against primary text (dossiers + SRC first, the web second). Record: verdict SUPPORTED (exact source words) / CORRECTED (memo wrong; give the exact source words and the exact replacement text) / SOFTEN (no support: replacement with "not established" or "our inference") / CUT / CANNOT VERIFY (say why and where you looked).
3. Known items to settle explicitly (each gets its own row even if the memo handles it already):
   - ABA Formal Opinion 512: which copy the memo cites, and what the dossier shows about the primary text and the mirrors. Fix link text and mark wording to match (primary, faithful mirror, or secondary).
   - United States v. Heppner: every quotation and characterisation against the opinion TEXT per dossier-S2; the correct docket URL; what the ruling does and does not decide (it concerns a defendant's own use of a public AI platform, unless the text shows otherwise).
   - Any other ruling the memo names (e.g. Warner, E.D. Mich.): verified against the primary opinion per dossier-S2, or marked for the builder to drop if the primary cannot be verified.
   - E5 (NALP lateral hiring): the evidence sheet's "mostly larger firms" is wrong per errata-E5.md. If the memo repeats it or builds on it, give the corrected text.
   - Every other sheet item the memo uses (E1-E8): check the memo's words against the source, not against the sheet. Dossier-S3 lists sheet errors for E3, E4, E5, E6, E8.
   - "L1" or any other "our inference" label: confirm it is attached to the inference it covers and not to a sourced fact.
   - Every "unverified" mark in v1: either get the source verified (new receipt) and supported, or keep it unverified and say exactly why.
   - Part (7): every statement about the persona's earlier memos. Open the earlier memos and check each quotation by grep; quote the earlier text with file path and line. Give corrected text if a claim misstates them.
4. (Coordinator note, added after the first runs: in refs-v4.json each `title` must be the source's exact title, not a paraphrase or "Author et al.", or Crossref/OpenAlex cannot match it; for Heppner use the ECF No. 27 PDF https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf, not the docket page, which returns 403 to the resolver. Do not add optional links that only add an unverified mark.)
   Write E/refs-v4.json: [{"id","title","year","doi","url"}] for every link the v4 memo should cite (original links kept unless corrected; mirrors labelled in the title). Then:
   `cd /home/micha/dev/ai_ap_outcomes && python3 -m scripts.ars_portable verify --refs E/refs-v4.json --out E/receipt-v4.json` (with E written out as the repo-relative path). If a resolver rate-limits (Semantic Scholar 429, OpenAlex budget), wait about 60 seconds and retry once; keep the first attempt as receipt-v4-attempt-1.json. The receipt records errors honestly; never edit it.
5. Write E/sourcing-v4-note.md:
   (a) header: persona, date, inputs used, receipt-v4 sha256 (`sha256sum`), resolver results.
   (b) the claim ledger table: id | memo text (exact) | verdict | source words (exact, with locator and copy URL) | receipt mark | text-verified or image-only.
   (c) FIX LIST for the builder: numbered, each "replace EXACT OLD TEXT with EXACT NEW TEXT" (or "delete EXACT TEXT"), each pointing to a ledger id. Only changes the evidence requires. Also the Citations rows exactly as they should appear in v4 (link text, URL, mark copied from receipt-v4.json).
   (d) quotation check summary: number of quotations, number matched exactly in text, image-only, corrected, cut.
   (e) what could not be verified, and why.
   (f) anything Michael must decide.

## Report to the dispatcher (under 200 words)
Files written, receipt sha256, counts (claims checked; supported / corrected / softened / cut / cannot verify; quotations matched), and the most important correction.
