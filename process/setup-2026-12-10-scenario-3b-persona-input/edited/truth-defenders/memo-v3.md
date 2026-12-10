# Truth Defenders — Scenario 3b Memo (round: scenario-3b-truth-defenders)

Assume the ruling happens: courts hold that using third-party AI waives privilege or work-product protection. Its status is not established; this is the instructed hypothetical. Professional duty stays with licensed lawyers.

## (1) Map placement

Lawyers still do and check the work; sensitive material shifts onto private or locally hosted models, because anything touching a third party risks disclosure (our inference, not sourced). The supervising lawyer still owes competence and independent review (E1, verified). Custody infrastructure is the new cost, passed to clients (our inference, not sourced).

## (2) Causal chain

This chain is our inference; no step is sourced or established. Waiver risk → risk committees order AI off third-party APIs → firms host local models → the verification record sits inside the firm, invisible to opponents and courts → contestability drops for everyone but the well-resourced → the market splits into firms that can prove their evidence chain and those that cannot.

## (3) Where the map is wrong

Our reading: privilege protects candid fact-building. If protection were waived, the verification record would lose it; "discoverable" means only "open to a discovery request" under Rule 26 (our inference). "Surveillance" is this card's word for an opponent's view into how work is done, not a legal term. No source read. Our inference: private models keep that view closed, at the cost of the split. The map implies private hosting keeps verification workable; tested models hallucinated "between 58% of the time with ChatGPT 4 and 88% with Llama 2" on case-law questions (E2, verified). The abstract does not compare hosting; that verification is needed regardless is our inference.

## (4) Juniors

Juniors learn custody rules more than contestable verification; fact-establishing training thins (our inference, not sourced). The NALP release (E4, verified) reports 2L offer volume "essentially flat, increasing by just 0.4%"; I found no mention of AI in it. An AI effect on junior hiring is not established.

## (5) Professional-responsibility and privilege rules via the resolver route

ABA Formal Opinion 512 (E1, verified) says "the lawyer is fully responsible for the work on behalf of the client." It does not discuss privilege or waiver; that third-party disclosure is a privilege question is our inference.

Model Rule 1.6 (MR16, verified, archived copy): 1.6(a) bars revealing "information relating to the representation of a client" without consent; 1.6(c) requires "reasonable efforts to prevent the inadvertent or unauthorized disclosure". Neither mentions AI or waiver.

FRCP 26(b)(3) (FRCP26, verified) protects materials "prepared in anticipation of litigation or for trial"; 26(b)(1) reaches "any nonprivileged matter that is relevant". It mentions neither AI nor waiver. Our inference: under the assumed ruling, 26(b)(3) would not shield AI-generated materials.

The assumed ruling is not established. United States v. Heppner (HEPPNER, verified), a criminal case (S.D.N.Y., 17 Feb 2026), held a defendant's AI-platform exchanges "not protected from Government inspection by either the attorney-client privilege or the work product doctrine"; he "acted on his own." The documents were seized under a warrant, so this is not a Rule 26 ruling and concerns one defendant's own use. Whether it extends to counsel-directed use is not established.

## (6) Signpost by 2030, and what would show us wrong

A reported privilege decision on third-party AI at least as broad as the assumed ruling (Heppner, narrower, does not count). What shows me wrong: a decision that preserves contestability (verification logs disclosable while model internals stay protected), so the split never hardens.

## (7) Difference from our earlier memos

Pass 1 and pass 2 (3b) say the split is "read as an evidentiary split, not a vendor choice"; pass 2 and the supplement, not pass 1, call it "an evidentiary caste system". They already say "contestability drops for everyone but the well-resourced". New here: private-model infrastructure is affordable only to the resourced (our inference, not sourced), so even the privilege-preserving move accelerates the split; protection must reach smaller firms.

## Citations

|#|Source|Link|Status|
|---|---|---|---|
|E1|ABA Formal Opinion 512|https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf|verified|
|E2|Large Legal Fictions|https://doi.org/10.1093/jla/laae003|verified|
|E4|NALP press release|https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf|verified|
|MR16|ABA Model Rule 1.6 (archived)|https://web.archive.org/web/2024/https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_6_confidentiality_of_information/|verified|
|FRCP26|FRCP Rule 26|https://www.law.cornell.edu/rules/frcp/rule_26|verified|
|HEPPNER|United States v. Heppner (S.D.N.Y. 2026)|https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf|verified|

## Methods

- ARS protocol (quick mode) at 140a4d6 via ars_portable; receipt sha256 c37c48cc79d17f10fbd9b5f94b1203a24cbc345c78badf1a9de4da5e607f29ee
- Editing (10 Dec 2026, Michael's instruction): sourcing audit, structure/trim by Claude Sonnet editors; polish candidates by Claude Haiku editors (quiron, humanizer, unslop skills); merge by a Claude Opus editor. Persona argument unchanged.
- Ran `python3 -m scripts.ars_portable verify` on six references; resolvers answered: arxiv, crossref, openalex, semantic-scholar. E2 verified by indexing; others by a live link answering 200 and the editor's reading. Marks copied from receipt-v1.json.
- Disclosure: post-hoc further-input round on branch 3b, written after the original run at the coordinator's request; isolation observed, not enforced. Card: Truth Defenders v0.1 (cutoff 2026-10-14). ARS claim packet not supplied; evidence sheet used (deviation recorded).
