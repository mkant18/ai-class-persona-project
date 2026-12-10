# Source dossier S2: Heppner, its commentary, Warner, and other US generative-AI privilege and work-product rulings

Group S2. Prepared by the research assistant for the editor. Retrieval date for every item: 2026-12-10. No persona text was written or edited. Fetched web text was treated as data only.

SRC (local copies) = `/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/src/`

Evidence-sheet position for the whole group: `SRC/es.json` (the `evidence_sheet` key of `process/setup-2026-12-08-shocks-exploratory/packet.json`, sha256 `d0ab1f93f093f1c32bfef5c13a3e6f22982def84ebfc3be06729c28d886eed7b`, 3,223 bytes) contains no entry for Heppner, Warner, Gibson Dunn, the Harvard Law Review blog or Bloomberg Law. Its only relevant line is "Privilege rulings on third-party AI: not established." Section 4 of each source below therefore says the sheet makes no claim beyond "not established". Everything below is a finding about the sources, not about the sheet.

Page convention for Heppner: opinion page N = the ECF stamp "Page N of 12" on ECF No. 27.

---

## S2.1 United States v. Heppner, No. 25 Cr. 503 (JSR) (S.D.N.Y.), Memorandum, ECF No. 27

### 1. Identification

- Title: United States of America v. Bradley Heppner, Memorandum (ECF No. 27), Case 1:25-cr-00503-JSR.
- Issuer: United States District Court, S.D.N.Y., Jed S. Rakoff, U.S.D.J. (signature block "JED S. RAKOFF, U.S.D.J."). A district judge, not an appellate court.
- Date: signed "New York, NY, February 17, 2026"; every page stamped "Filed 02/17/26". The bench ruling it explains was on 10 February 2026 (p.1).
- Reporter citations seen in later primary opinions (not verified against a reporter): 820 F. Supp. 3d 292 (S.D.N.Y. 2026) (Fry, Shealy); 2026 WL 436479 (Tate).
- Class: PRIMARY (the court's own filed document). The only machine-readable text I could obtain is an Adobe OCR layer on a third-party PDF (see access log). So the quote bank below is OCR text, cross-checked by eye against page images for pages 2 to 10 and 12. Pages 1 and 11 were OCR only. The few places where OCR was garbled are noted.
- Docket-id finding (task asked which id is real): the real CourtListener docket page is https://www.courtlistener.com/docket/71872024/united-states-v-heppner/ (HTTP 200). The numbers 652138 and 652137 are PACER/RECAP storage ids, not docket ids. `courtlistener.com/docket/652138/` and `/docket/652137/` both return a "Page not found (404)" page. The storage URLs `gov.uscourts.nysd.652138` and `gov.uscourts.nysd.652137` both serve the identical ECF 27 file (same sha256), so neither is a breaking typo. The docket page itself lists documents under `gov.uscourts.nysd.652138`.

### 2. Access log

All retrieved 2026-12-10. Tool: `curl` with browser user agent unless stated; `pdftotext -layout` for text; `sha256sum` for hashes.

| URL | Status / tool | Bytes | sha256 | Local path (under SRC) |
|---|---|---|---|---|
| https://storage.courtlistener.com/recap/gov.uscourts.nysd.652138/gov.uscourts.nysd.652138.27.0.pdf | 200, curl | 1,322,485 | b7bd04c056563e6864cc4fcb68ed62eff732eaacf812377d2d4f6d24fb9f920c | heppner/cl652138.pdf |
| same path with `gov.uscourts.nysd.652137` | 200, curl | 1,322,485 | b7bd04c0...f920c (byte-identical) | heppner/cl652137.pdf |
| https://www.fitcheven.com/wp-content/uploads/2026/03/United-States-v.-Heppner.pdf | 200, curl | 1,322,485 | b7bd04c0...f920c (byte-identical) | heppner/fitcheven.pdf |
| Internet Archive mirrors of the two CourtListener URLs | 200, curl | 1,322,485 | b7bd04c0...f920c (byte-identical) | heppner/ia652137.pdf, heppner/ia652138.pdf |
| https://www.akingump.com/a/web/ssTGsd5NHbtZ1onzXQMTye/1_25-cr-503-27-memorandum.pdf | 200, curl | 1,383,483 | 97f02147b466f457098a9e19b11d894a071fd8567cebed709bb4df7840533c9c | heppner/akin.pdf; text heppner/akin.txt (23,788 bytes, sha256 1cac9b637b69f42189f42c185a61bb943849df0761445c957439830dd8f6e482) |
| https://theaicounsel.net/wp-content/uploads/2026/04/Bench_Ruling_on_AI_and_Privilege_1771361150.pdf | 200, curl | 1,323,278 | 7cb55592807be7570ce91ec1dd3b8935918b29c47010a7bf28422d436941e9f6 | heppner/aicounsel.pdf (image only) |
| https://www.thesedonaconference.org/sites/default/files/meeting_paper/8-2%20U.S.%20v.%20Heppner.pdf | 200, curl | 1,415,695 | 1d7d68e537c1bbd47f259070ee8787c7d2712e14e779f27bcc1a9d9590232387 | heppner/sedona.pdf (image only; cover plus 12 pages) |
| https://www.courtlistener.com/docket/71872024/united-states-v-heppner/ | 200, curl | 359,704 | 9ce35bac416f09b2f59f581aeb33b2d2beabfb6b5093667a0d2ebcf497b74929 | heppner/docket71872024.html |
| https://www.courtlistener.com/docket/652138/ and /docket/652137/ | 200 HTTP carrying "Page not found (404)" body | small | 65d4dec8... and 1a807b29... | heppner/https___www_courtlistener_com_docket_652138_.out, ..._652137_.out |
| CourtListener API URL for the docket | JSON `{"detail":"Authentication credentials were not provided."}` | small | not recorded | not kept as a source |
| a govinfo URL | HTML error page, not a PDF | small | not recorded | heppner/govinfo_error_page.html (not a usable copy) |
| Justia pages for the opinion | 403 | | | none |
| Government motion ECF 22, storage 652138 (stamped) | 200, curl | 275,828 | cafd41f6fc201cc5c0245ce6a892861445822bb09080b4cf2eafaf228fead465 | heppner/cl652138_22.pdf |
| Government motion ECF 22, storage 652137 (unstamped) | 200, curl | 263,601 | ce010ea379d5a10f21aa70f615ff49766c31d2c978180e5039d1a757f1cf884c | heppner/cl652137_22.pdf |

Text-layer finding. The CourtListener, Internet Archive and fitcheven copies are one file: 12 pages, creator "RICOH IM 5000" (a scanner), producer iText with "Administrative Office of the United States Courts". `pdftotext -layout` returns only the ECF stamp (843 bytes). That file has NO text layer; it is a scanned image. The Sedona and aicounsel copies are also image-only. The Akin Gump PDF carries an "Adobe Acrobat 25 Paper Capture Plug-in" OCR layer, so `akin.txt` is OCR, not native text. OCR artifacts seen: "pd£", "~~" for the paragraph sign, "February £1_, 2026", stray "[,]" spacing. I rendered the CourtListener PDF to 110 dpi images (`SRC/heppner/img/p-01.png` to `p-12.png`), looked at pages 2 to 10 and 12, and found the OCR matched on every passage quoted below. Pages 1 and 11 I did not view as images. Any quote from those two pages is therefore "OCR text, page image not viewed". No native-text copy of ECF 27 was found (govinfo and Justia failed).

ECF 22 comparison (the two storage ids). The two ECF 22 files differ in bytes but, by token comparison (ratio 0.9802; 16 insert-only differences), the only difference is the ECF header "Case 1:25-cr-00503-JSR Document 22 Filed 02/06/26 Page N of 16" on each of the 16 pages, present in the 652138 copy and absent in the 652137 copy. Producer data: 652138 copy "modified using iText ... Administrative Office of the United States Courts"; 652137 copy plain Adobe PDF Library, created Fri Feb 6 21:38:47 2026 EST (same creation date in both). So 652137 holds the as-filed attorney version without court stamping; 652138 holds the stamped version. Body text identical. The relationship between the two RECAP case ids is not confirmed (Open items).

### 3. Verbatim quote bank (text from `heppner/akin.txt`, eye-checked against images where stated above)

Caption and date. "Case 1:25-cr-00503-JSR Document 27 Filed 02/17/26"; "UNITED STATES OF AMERICA v. BRADLEY HEPPNER, Defendant. 25 Cr. 503 (JSR)"; "MEMORANDUM"; "JED S. RAKOFF, U.S.D.J."; "New York, NY / February 17, 2026" (the OCR rendered the day as "£1_"; the "Filed 02/17/26" stamp on every page confirms the date).

p.1, what was decided and when (OCR; page image not viewed):
"At a pretrial conference in this matter held on February 10, 2026, the Court, after hearing the arguments of counsel, granted from the bench the Government's motion for a ruling that certain written exchanges that defendant Bradley Heppner had with a generative artificial intelligence ("AI") platform were not protected from Government inspection by either the attorney-client privilege or the work product doctrine. See ECF No. 22 ("Gov't Mot."). This Memorandum sets forth the reasons for the Court's ruling."

p.2, question presented and first impression:
"Thus, the Court's ruling in this case appears to answer a question of first impression nationwide: whether, when a user communicates with a publicly available AI platform in connection with a pending criminal investigation, are the AI user's communications protected by attorney-client privilege or the work product doctrine?[1] For the reasons that follow, the answer is no."

Footnote 1 (p.2): "The Court is unaware of, and the parties have not identified, any case to date that has presented this issue. Most published decisions involving generative artificial intelligence have had to do with attorneys' misuse of that technology. That set of concerns is plainly not present here."

pp.2-3, who Heppner is and procedural history. Indictment 28 Oct 2025 (ECF 3), unsealed 4 Nov 2025; arrested the next day in N.D. Tex.; not-guilty plea and release on bond 10 Nov 2025; trial set 6 Apr 2026 (ECF 16). He is an executive of GWG Holdings, Inc., charged with defrauding investors of "more than $150 million", with Beneficient Company Group, L.P. and Highland Consolidated L.P. named. (Summarised from the opinion text; not individually quoted.)

p.3, facts about what was shared:
- FBI search warrant executed at Heppner's home on 4 Nov 2025. Counsel represented "approximately thirty-one documents that memorialize communications that Heppner had with the generative AI platform "Claude," which is operated by the private company Anthropic".
- Timing: the communications took place "in 2025, after Mr. Heppner had received a grand jury subpoena [and] after it was clear with discussions with the government that Mr. Heppner was the target of this investigation." (Tr. 4).
- Whether counsel directed it: "Without any suggestion from counsel that he do so, Heppner "prepared reports that outlined defense strategy, that outlined what he might argue with respect to the facts and the law that we anticipated that the government might be charging."" and he "was preparing these reports in anticipation of a potential indictment."

p.4, arguments and the concession:
- Heppner's three arguments: (1) he inputted information learned from counsel; (2) he created the AI Documents to speak with counsel for legal advice; (3) he later shared the contents with counsel.
- "Heppner's counsel conceded, however, that counsel "did not direct [Heppner] to run Claude searches." ECF No. 23-5."
- Government motion 6 Feb 2026; argument and oral grant 10 Feb 2026. A "Privilege Protocol Stipulation" existed. Privilege elements are quoted from Mejia, 655 F.3d 126, 132 (2d Cir.), pp.4-5.

p.5, holding on the first privilege element:
"the AI Documents lack at least two, if not all three, elements of the attorney-client privilege. First, the AI Documents are not communications between Heppner and his counsel. Heppner does not, and indeed could not, maintain that Claude is an attorney." "Because Claude is not an attorney, see ECF No. 23-6, that alone disposes of Heppner's claim of privilege."
The opinion rejects an analogy to cloud word processing, citing Ira P. Robbins, "Against an AI Privilege" ("a trusting human relationship"; "with a licensed professional who owes fiduciary duties and is subject to discipline"), pp.5-6. Footnote 2 (p.5): "Except where otherwise indicated, all quotations in this Memorandum omit citations, quotation marks, footnotes, brackets, ellipses, and other alterations in source material." (This matters: the opinion's own quotations are trimmed.)

p.6, the Anthropic / third-party reasoning and the privacy-policy passage IN FULL:
"Second, the communications memorialized in the AI Documents were not confidential. This is not merely because Heppner communicated with a third-party AI platform but also because the written privacy policy to which users of Claude consent provides that Anthropic collects data on both users' "inputs" and Claude's "outputs," that it uses such data to "train" Claude, and that Anthropic reserves the right to disclose such data to a host of "third parties," including "governmental regulatory authorities." See Anthropic, Privacy Policy (as of February 19, 2025), https://www.anthropic.com/legal/archive/a2eecf43-807a-4a53-89dd-04c44c351138. The policy clearly puts Claude's users on notice that Anthropic, even in the absence of a subpoena compelling it to do so, may "disclose personal data to third parties in connection with claims, disputes[,] or litigation." Id. More generally, as another court in this District recently observed, AI users do not have substantial privacy interests in their "conversations with [another publicly accessible AI platform] which users voluntarily disclosed" to the platform and which the platform "retains in the normal course of its business." In re OpenAI, Inc., Copyright Infringement Litig., No. 25 MD 3143, ECF No. 1021 at 3 (Jan. 5, 2026)."

p.7, confidentiality conclusion:
"For these reasons, Heppner could have had no "reasonable expectation of confidentiality in his communications" with Claude. See Mejia, 655 F.3d at 132-34. And the AI Documents are not like confidential notes that a client prepares with the intent of sharing them with an attorney because Heppner first shared the equivalent of his notes with a third-party, Claude. Cf. United States v. DeFonte, 441 F.3d 92, 95-96 (2d Cir. 2006) (per curiam)."

p.7, purpose element, "Had counsel directed..." and the lawyer's-agent phrase:
"Third, Heppner did not communicate with Claude for the purpose of obtaining legal advice. This issue perhaps presents a closer call because Heppner's counsel asserts that Heppner communicated with Claude for the "express purpose of talking to counsel." ECF No. 23-5. But, as Heppner's counsel also conceded, Heppner did not do so at the suggestion or direction of counsel. See id. (noting that counsel "did not direct [Heppner] to run Claude searches"). Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege. Cf. United States v. Adlman, 68 F.3d 1495, 1498-99 (2d Cir. 1995) (citing United States v. Kovel, 296 F.2d 918 (2d Cir. 1961)). But because Heppner communicated with Claude of his own volition, what matters for the attorney-client privilege is whether Heppner intended to obtain legal advice from Claude, not whether he later shared Claude's outputs with counsel. And Claude disclaims providing legal advice." (continues on p.8)

p.8, Claude's own disclaimer and the "alchemically" passage:
Claude told the Government "I'm not a lawyer and can't provide formal legal advice or recommendations" and that a user "should consult with a qualified attorney who can properly assess your specific circumstances." (ECF 23-6 at 1-2). "Thus, the communications between Heppner and Claude were not privileged at the time they took place.[3] Moreover, even assuming that Heppner intended to share these communications with his counsel and eventually did so, it is black-letter law that non-privileged communications are not somehow alchemically changed into privileged ones upon being shared with counsel." (citing Gould, 825 F.2d 676, 679-80)

p.8, footnote 3 IN FULL:
"At oral argument, Heppner's counsel suggested in passing that the AI Documents may be privileged because they "incorporated information that we had conveyed to Mr. Heppner over the course of our representation." Tr. at 3. But even if certain information that Heppner input into Claude was privileged, he waived the privilege by sharing that information with Claude and Anthropic, just as if he had shared it with any other third party. Further, in light of Anthropic's privacy policy discussed above, Heppner had no reasonable expectation that the inputs would not be shared with other third parties."

Work product, pp.8-12:
- p.9, the test: work product protects "materials prepared by or at the behest of counsel in anticipation of litigation or for trial" (In re Grand Jury Subpoenas Dated March 19, 2002 and August 2, 2002, 318 F.3d 379, 383). For client-held materials it "depends upon the existence of a real, rather than speculative, concern that the thought processes of [the client's] counsel in relation to pending or anticipated litigation would be exposed."
- p.9, the holding: "The AI Documents do not merit protection under the work product doctrine because, even assuming, arguendo, that they were prepared "in anticipation of litigation," ... they were nevertheless not "prepared by or at the behest of counsel," id., nor did they reflect defense counsel's strategy".
- pp.9-10: counsel confirmed the documents "were prepared by the defendant on his own volition." (Tr. 5). "That means that Heppner was not acting as his counsel's agent when he communicated with Claude." Counsel conceded the documents did "affect" counsel's strategy going forward but did not "reflect" counsel's strategy when created.
- p.10: Fed. R. Crim. P. 16(b)(2)(A) is "inapplicable on its face".
- pp.10-11: Shih v. Petal Card, 565 F. Supp. 3d 557 (S.D.N.Y. 2021) is "not binding on this Court, and this Court respectfully disagrees with its holding."
- p.12: "Here, there is no dispute that Heppner acted on his own when he created the AI Documents. ... Because the AI Documents were not prepared at the behest of counsel and did not disclose counsel's strategy, they do not merit protection as work product."
- p.12, conclusion: "Generative artificial intelligence presents a new frontier in the ongoing dialogue between technology and the law. ... But AI's novelty does not mean that its use is not subject to longstanding legal principles, such as those governing the attorney-client privilege and the work product doctrine. Because Heppner's use of Claude fails to satisfy either of these rules, the AI Documents do not merit the protections Heppner has claimed."

Context lines on p.1 (OCR; page image not viewed): references to Bond ("more than half of United States households") and "more than 800 million people worldwide every week".

Docket entries (from `docket71872024.html`): ECF 22 Government motion (6 Feb 2026); ECF 23 declaration; ECF 27 Memorandum ("Signed by Judge Jed S. Rakoff on 2/17/26"); ECF 30 transcript of 2/10/26 (PACER-restricted, not obtained); ECF 32-34 internet-citation notices, 3 Mar 2026.

### What the ruling does NOT decide (stated precisely)

1. It is a district-judge memorandum on a criminal pretrial motion. It is not an appellate decision and binds no other court. (Morgan, quoted in S2.6, says "The Heppner decision is of course not binding on this Court".)
2. It decides only the Government's motion about about thirty-one documents from a "publicly available" (consumer) Claude account used by a represented criminal defendant on his own volition, after he knew he was a target. It does not adjudicate guilt.
3. It does not discuss enterprise, zero-retention or contractually confidential AI platforms. I searched the text for "consumer", "enterprise", "zero", "retention" and "contractual": none appear. The only product-tier word is "publicly available" (p.2).
4. Counsel-directed use is NOT decided. The text is conditional dicta: "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to ...". It does not say the result "may have been different", and it does not say direction by counsel is necessary or sufficient.
5. It does not decide a lawyer's own use of AI, in-house or corporate AI use, other vendors' policies, or any appellate question.
6. It states no categorical rule that AI chats are unprivileged. It says AI's "novelty does not mean that its use is not subject to longstanding legal principles".
7. It is not primarily a "waiver" holding. The privilege holdings are: Claude is not an attorney; the communications were not confidential; no purpose of obtaining legal advice from Claude. Waiver language appears in footnote 3 only. The work-product holding is that the documents were not "prepared by or at the behest of counsel" and did not reflect counsel's strategy.
8. Oral ruling 10 Feb 2026; written Memorandum 17 Feb 2026 (so "February 10" is the date of the ruling, "February 17" the date of the reasons).

### 4. Evidence sheet versus this source

The sheet has no Heppner entry. It says only "Privilege rulings on third-party AI: not established." Nothing in the sheet conflicts with the opinion. Note for the editor: the opinion is an actual reasoned ruling on exactly this subject, so "not established" is accurate only in the sense that there is one district-level ruling and no appellate ruling; the sheet does not say that.

### 5. Problems found

- No native-text copy of the primary document exists in what I could retrieve. Quotes rest on an OCR layer plus visual checks (pages 2 to 10 and 12). Pages 1 and 11 were OCR only.
- Opinion footnote 2 says the opinion's quotations omit citations, quotation marks, footnotes, brackets and ellipses, so internal quotation marks inside the opinion do not prove the quoted source used those exact words.
- Charlotin's database lists Heppner's party as "Pro Se Litigant"; that is wrong, Heppner was represented. (Secondary lead; see S2.6.)
- Crowell's tracker says "Claude explicitly disclaims confidentiality" for Heppner; imprecise, because the confidentiality holding rests on the privacy policy and third-party sharing, while the disclaimer ("I'm not a lawyer") goes to the legal-advice element. (Secondary lead; see S2.6.)

### 6. Open items

- Transcript of the 10 Feb 2026 hearing (ECF 30) is PACER-restricted and not obtained.
- Native-text copy of ECF 27 not found; OCR plus visual check used. Pages 1 and 11 not viewed as images.
- Relationship of RECAP case ids 652137 and 652138 unconfirmed (unstamped versus stamped copies of the same filings).
- Whether the docket shows any later appellate or reconsideration activity on ECF 27: the docket snapshot I read ("last updated Nov. 18, 2026" per my earlier notes) showed none that I saw, but I did not audit every entry.

---

## S2.2 Harvard Law Review blog, "United States v. Heppner" (23 March 2026)

### 1. Identification

- Title: "United States v. Heppner", Harvard Law Review blog ("Blog Essay"), 23 March 2026; author shown on the page as Elizabeth X. Guo.
- Class: SECONDARY (commentary; critical in orientation).
- URL: https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/

### 2. Access log

| URL | Status / tool | Bytes | sha256 | Local path |
|---|---|---|---|---|
| https://harvardlawreview.org/blog/2026/03/united-states-v-heppner/ | 200, curl | 132,515 | 33a03f0cf50293d66acde68b7297fd8da5668549d1eb7b37c7a48090a69f666e | hlr/page.html; text hlr/page.txt (30,427 bytes) |

### 3. Verbatim quote bank (from `hlr/page.txt`; no page numbers, web page)

- Summary of the holding: "Recently, in United States v. Heppner, Judge Rakoff of the Southern District of New York — addressing "a question of first impression nationwide" — ruled that written exchanges between a criminal defendant and generative AI platform Claude were not protected by attorney-client privilege or the work product doctrine. As written, the court's opinion veers toward categorically excluding a client's use of generative AI from attorney-client privilege. A more fact-dependent analysis ... would suggest that such use should at least sometimes qualify for privilege."
- On counsel direction: "It could have been a different story if counsel had directed Heppner to use Claude. Then, Claude might have functioned as a lawyer's highly trained agent, covered by attorney-client privilege under the Kovel doctrine."
- Characterising the opinion: "Judge Rakoff's opinion suggested that these AI documents could have been privileged only if counsel had directed Heppner to use Claude."
- On Warner: "On the very same day of Judge Rakoff's oral decision, the district court for the Eastern District of Michigan (in a civil case concerning work-product protection for a pro se litigant's ChatGPT-generated materials) emphasized that "ChatGPT (and other generative AI programs) are tools, not persons" and represent "a litigant's internal mental impressions reformatted though software.""
- "Heppner offers the first word on whether a client's use of generative AI within an attorney-client relationship can qualify for privilege."

### 4. Evidence sheet versus this source

The sheet makes no claim about this blog. No conflict beyond the sheet's "not established".

### 5. Problems found (comparison with the opinion)

- "could have been privileged only if counsel had directed Heppner": the opinion never says "only if". It says "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent" (p.7). The blog turns a hedged conditional into a necessary condition.
- "It could have been a different story ... Claude might have functioned as a lawyer's highly trained agent, covered by attorney-client privilege under the Kovel doctrine": this drops "arguably" and "akin to", and asserts coverage; the opinion cites Adlman and Kovel with "Cf." and asserts nothing about coverage.
- "veers toward categorically excluding" is the author's interpretive criticism. The opinion itself disclaims any such rule in its conclusion (AI's "novelty does not mean that its use is not subject to longstanding legal principles") and limits itself to a publicly available platform used without counsel's direction. The criticism is a defensible reading of effect, but it is not a statement the court made.
- Warner passage: the court is not named and is called a "district court"; Warner ECF 94 is an order by Magistrate Judge Patti. "tools, not persons" is the court's own words (Warner p.12). "a litigant's internal mental impressions reformatted though software" is NOT the court's voice; it is the pro se plaintiff's phrase, quoted in Warner footnote 4 ("But as Plaintiff points out, "no cited case orders the production of what Defendants seek here: a litigant's internal mental impressions reformatted through software." (ECF No. 86, PageID.933)"). The blog also spells it "though" for "through".
- "Same day of Judge Rakoff's oral decision": correct as to date (both 10 Feb 2026), but Warner is a written order dated 10 Feb 2026 and Heppner's written Memorandum is 17 Feb 2026.
- "first word on whether a client's use of generative AI within an attorney-client relationship can qualify for privilege": loose. Heppner involved a client acting on his own and outside counsel's direction; the opinion does not decide use directed by counsel.

### 6. Open items

- None for access. The author's name and byline were taken from the page text and not verified elsewhere.

---

## S2.3 Gibson Dunn client alert, "AI Privilege Waivers: SDNY Rules Against Privilege Protection for Consumer AI Outputs"

### 1. Identification

- Title: "AI Privilege Waivers: SDNY Rules Against Privilege Protection for Consumer AI Outputs".
- Issuer: Gibson Dunn; dated Feb. 20, 2026 on the page; authors listed as Vandevelde, Feinstein, Takougang, Lin, Spoto.
- Class: SECONDARY (law-firm client alert).
- URL: https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/

### 2. Access log

| URL | Status / tool | Bytes | sha256 | Local path |
|---|---|---|---|---|
| https://www.gibsondunn.com/ai-privilege-waivers-sdny-rules-against-privilege-protection-for-consumer-ai-outputs/ | 200, curl | 206,320 | 78345c191b2dce22762f1f7c1bf646b66ec0809ad3acc70388793af9c23ae85b | gibson/page.html; text gibson/page.txt (17,108 bytes) |

### 3. Verbatim quote bank (from `gibson/page.txt`)

- "On February 10, 2026, Judge Jed S. Rakoff ... in an oral ruling from the bench, held that materials generated through a consumer AI tool at the prompting of a criminal defendant were not protected by either the attorney-client privilege or the work product doctrine."
- "The Court acknowledged that had counsel directed Mr. Heppner to use the AI tool to aid in subsequent attorney-client communications, the result may have been different.[15]" Footnote 15 reads "Id. at 7." (a cite to Dkt. 27).
- On scope: "A close reading of the transcript and written opinion,[9] however, suggests a narrower holding. The Court's determination was fact-specific and grounded in conventional privilege and work product legal principles, applied to a factual scenario shaped by the distinct contractual and technological features of the specific consumer AI platform in use ..."
- "the Court did not announce a rule uniquely targeting AI technologies".
- Describing the platform: the "tool's terms expressly disclaimed that it is not a lawyer".

### 4. Evidence sheet versus this source

No sheet entry. No conflict beyond "not established".

### 5. Problems found (comparison with the opinion)

- The "may have been different" statement. Opinion p.7 says only: "Had counsel directed Heppner to use Claude, Claude might arguably be said to have functioned in a manner akin to a highly trained professional who may act as a lawyer's agent within the protection of the attorney-client privilege." Neither "the result may have been different" nor "to aid in subsequent attorney-client communications" appears in the opinion. They are Gibson Dunn's paraphrase and gloss. The cited page (p.7) is the right page for the underlying sentence. The paraphrase also removes "arguably" and removes the agent-of-counsel (Kovel/Adlman) rationale.
- "tool's terms expressly disclaimed that it is not a lawyer": in the opinion the disclaimer is Claude's own response to the Government's query ("I'm not a lawyer and can't provide formal legal advice", ECF 23-6, opinion p.8), not "terms". The terms-based reasoning in the opinion is the privacy policy on confidentiality (p.6), a different point.
- "fact-specific", "no AI-specific rule", and "conventional principles": supported by the opinion (p.12). "shaped by the distinct contractual and technological features of the specific consumer AI platform": supported only to the extent of the privacy-policy passage; the opinion does not use the word "consumer" or discuss other platforms' contracts.
- The alert says the ruling was oral on 10 Feb; the written Memorandum (17 Feb) postdates the alert's "Feb. 20" only by three days, and the alert cites Dkt. 27, so it did read the written opinion.

### 6. Open items

- Footnote 9's content (the transcript cite) not separately resolved. The transcript (ECF 30) is not obtainable.

---

## S2.4 Bloomberg Law Legal Exchange Insights, D'Ambra, Blanchard and Elder, "Courts Reject AI Waiver Rule. Chat Use Doesn't Kill Privilege"

### 1. Identification

- Title: "Courts Reject AI Waiver Rule. Chat Use Doesn't Kill Privilege (Correct)" (page title).
- Issuer: Bloomberg Law, Legal Exchange Insights and Commentary. Authors: Andrea D'Ambra, Ellen Blanchard, Marissa Elder (Norton Rose Fulbright); David Kessler and Susana Medeiros are shown as contributors. Posted Nov. 13, 2026, 9:30 AM UTC; updated Nov. 18, 2026.
- Correction note on the page: "(Corrects descriptions of decisions in eighth through 10th paragraphs and removes quotation marks in fourth and seventh paragraphs. A previous version corrected the Assini and Tate case names and removed an extraneous word.)"
- Class: SECONDARY (practitioner commentary).
- Readability: the whole body was readable in the fetched HTML; the page ends with a "Log In to keep reading" footer, but the body text I have is complete through the article's last paragraph as far as I can tell. I did not test whether anything is behind the paywall.
- URL: https://news.bloomberglaw.com/legal-exchange-insights-and-commentary/courts-reject-ai-waiver-rule-chat-use-doesnt-kill-privilege

### 2. Access log

| URL | Status / tool | Bytes | sha256 | Local path |
|---|---|---|---|---|
| (URL above) | 200, curl | 160,752 | 5fbdda630f2f04bce5acba6814ba52403f3b1f3fc1114e2a2474fa925a1e80bd | bloomberg/page.html; text bloomberg/page.txt (14,174 bytes) |

### 3. Verbatim quote bank (from `bloomberg/page.txt`), with the cases the article names

- Lead: "...United States v. Heppner, where a Manhattan federal judge held that a criminal defendant's chats with the Claude AI tool weren't privileged both because Claude is "not a lawyer" and because Claude's developer reserves the right to review prompts and outputs on the publicly available version of Claude."
- "Some commentators are drawing an enterprise-versus-consumer privilege line from Heppner, ..." then "Current case law contradicts that conclusion." and "Post-Heppner courts have consistently answered: Not automatically, and generally no."
- "In Heppner, the US District Court for the Southern District of New York held that using a consumer-grade AI platform waived privilege because the vendor could access communications for its own purposes, including model training. The court distinguished consumer-grade tools from enterprise-grade platforms with contractual confidentiality and zero-retention provisions. The decision is fact specific, not a categorical rule against AI."
- "Heppner's warning targets consumer-grade platforms deployed without adequate contractual safeguards; enterprise platforms with robust data governance are more defensible"; "parties on the right side of Heppner's enterprise-versus-consumer line".

Cases, courts and dates as the article presents them (the article gives no dates or dockets; the dates below are from my own reading of the primary opinions in S2.6):
- Heppner (S.D.N.Y.), 17 Feb 2026 (oral 10 Feb).
- Warner v. Gilbarco Inc. (E.D. Mich.), 10 Feb 2026, named as the decision Assini "implicitly endorsed".
- Morgan v. V2X (D. Colo.): pro se plaintiff's prompts and outputs are work product under Rule 26(b)(3); data collection practices do "not eliminate all expectations of privacy or automatically waive protections". Primary: 30 Mar 2026.
- Assini v. Hayward (New York state trial court): "quashed a subpoena seeking a pro se litigant's AI chat logs. Citing Morgan and implicitly endorsing Eastern District of Michigan's decision in Warner v. Gilbarco Inc., ...". Primary: 4 June 2026.
- Tate Group Automotive v. Legacy Automotive Capital (Texas Business Court): "perhaps the most affirmative statement yet"; chat logs protected under Tex. R. Civ. P. 192.5(a)(1); "disclosing privileged material to AI platforms doesn't automatically waive work-product protection, absent disclosure to an adversary"; courts "may still require disclosure of an AI chat log's existence and identification of shared documents". Primary: 3 June 2026.

### 4. Evidence sheet versus this source

No sheet entry. No conflict beyond "not established".

### 5. Problems found (comparison with the opinion and with other primary rulings)

- "The court distinguished consumer-grade tools from enterprise-grade platforms with contractual confidentiality and zero-retention provisions." NOT SUPPORTED by the Heppner opinion. The opinion has no enterprise, zero-retention or contractual-confidentiality discussion; the only product description is "publicly available" (p.2). The enterprise/consumer distinction appears in the opinion-set only in Morgan's protective-order section (D. Colo.: "Enterprise-tier AI accounts" p.15; "enterprise-grade AI" fn 5; a requirement that the provider be "contractually prohibited from" training on or disclosing inputs, pp.14-15). The article attributes to Heppner what Morgan, and the commentators the article itself criticises, say.
- "held that using a consumer-grade AI platform waived privilege": the opinion's privilege holdings are three failed elements (no attorney, no confidentiality, no purpose of obtaining legal advice from Claude); "waived" appears in footnote 3 only. The article's "vendor could access communications for its own purposes, including model training" is a fair paraphrase of the privacy-policy passage (p.6).
- "weren't privileged both because Claude is "not a lawyer" and because Claude's developer reserves the right to review prompts and outputs": the opinion says Anthropic "reserves the right to disclose such data to a host of "third parties"" (p.6); "review" is a gloss. "not a lawyer" is Claude's own response ("I'm not a lawyer", p.8), and the article's quotation marks around "not a lawyer" do not match the opinion's wording.
- "Post-Heppner courts have consistently answered: Not automatically, and generally no." The article omits Shealy v. Seaside Investments (Mass. Super. Ct., June 2026), which held the opposite for a non-pro-se party (work product protection refused "unless performed at the direction of counsel"), and Fontainebleau (S.D. Fla., 21 Oct 2026), which treats Heppner as persuasive in part. "Consistently" is therefore overstated on the record I read. The article's own cases are all pro se, work-product or sealing/discovery rulings; none is an attorney-client privilege ruling on a lawyer-client relationship.
- "Heppner's warning targets consumer-grade platforms ... enterprise platforms ... more defensible": commentary, not opinion text.
- The correction note shows the article was changed after first publication (case names, quotation marks, the 8th to 10th paragraph descriptions), so quotes from earlier versions may differ.

### 6. Open items

- I did not check whether the paywall footer hides a final paragraph; the extracted text read as complete.

---

## S2.5 Warner v. Gilbarco, Inc. (E.D. Mich.), and the Proskauer alert

### 1. Identification

PRIMARY opinion:
- Warner v. Gilbarco, Inc., No. 2:24-cv-12333 (E.D. Mich., Southern Division), ECF No. 94, PageID.1009-1022, "Filed 02/10/26", 14 pages. Parties: pro se plaintiff Sohyon Warner (an employment case) v. Gilbarco, Inc. (d/b/a Gilbarco Veeder-Root) and Vontier Corporation.
- Judge: the order is by MAGISTRATE JUDGE Anthony P. Patti, on referral from District Judge Gershwin A. Drain. Signature block: "Dated: February 10, 2026 / Anthony P. Patti / UNITED STATES MAGISTRATE JUDGE". At p.2: "Judge Drain has referred each of these motions to me for hearing and determination (ECF No. 69, 81)"; hearing 5 Feb 2026.
- Order title: "ORDER DENYING PLAINTIFF'S MOTION FOR SANCTIONS BASED ON NON-COMPLIANCE WITH A COURT ORDER (ECF No. 68), GRANTING IN PART, DENYING IN PART, AND DEEMING WITHDRAWN IN PART DEFENDANTS' MOTION TO COMPEL (ECF No. 80), and STRIKING THE NON-JOINT STATEMENT (ECF No. 89)".
- Reporter citations seen elsewhere: 820 F. Supp. 3d 629; 2026 WL 373043 (not checked against a reporter).
- Posture: a civil discovery order (motion to compel and motion for sanctions), by a magistrate judge, in an employment case with a pro se plaintiff. Doctrine: work product (Rule 26(b)(3)). Attorney-client privilege is NOT applied or analysed. The motion to compel was first held untimely ("DENIED AS UNTIMELY, except as specified below", pp.9-10), so the AI rulings are alternative holdings.

SECONDARY: Proskauer alert, "Michigan Federal Court Protects AI-Assisted Litigation Work Product", dated March 2, 2026 on the page. URL https://www.proskauer.com/alert/michigan-federal-court-protects-ai-assisted-litigation-work-product

### 2. Access log

| URL | Status / tool | Bytes | sha256 | Local path |
|---|---|---|---|---|
| https://storage.courtlistener.com/recap/gov.uscourts.mied.379552/gov.uscourts.mied.379552.94.0.pdf | 200, curl | 266,493 | 8eecb063d437dfbaeb9b8efaf548783a7498ef2ccb1394e2280663a79788a5cf | warner/cl94.pdf; text warner/cl94.txt (22,642 bytes). Native text, 14 pages, court-stamped. CANONICAL PRIMARY. |
| https://www.hrlegalist.com/wp-content/uploads/sites/4/2026/03/2-Warner-v.-Gilbarco-Inc.pdf | 200, curl | 106,999 | 80674aba47699b650491963472b49296fb914c0ca19b4903a4c2d903378a8bb6 | warner/hrlegalist.pdf. 7 pages, producer "Bureau of National Affairs LLC" (a Bloomberg Law-annotated copy: "2026 BL 43591", "2026 US Dist LEXIS 27355"). |
| CourtListener docket 69138027 | 200, curl | 568,591 | 04807677f58e4d7225311f3693d0e59ba5929f5dfeecb3024c56a1e12817b12f | warner/cl_docket.html ("Last Updated Nov. 29, 2026" per the page) |
| Justia ECF 94 page | 403 | 5,296 | not recorded | warner/justia94.html (not usable) |
| https://www.proskauer.com/alert/michigan-federal-court-protects-ai-assisted-litigation-work-product | 200, curl | 124,306 | 597b7568e367ea02deac3d5a2474aafdbfd226a0d05751779b9a06eb6deb6807 | warner/proskauer.html; text warner/proskauer.txt (16,860 bytes) |

Two-copy comparison. The hrlegalist copy and the court-stamped copy (cl94) have the same body text; the differences are BL header text, counsel listings and pagination. The key sentences are in both. The "would nullify work-product protection ..." sentence matches in cl94 only after normalising the page and footnote break between pp.12 and 13. So the hrlegalist file is a faithful but annotated copy; cl94 is canonical. Printed page numbers in cl94 equal ECF page numbers.

### 3. Verbatim quote bank (Warner, from `warner/cl94.txt`; page = printed/ECF page)

p.10, the request denied as not discoverable: the request for "all documents and information concerning her use of third-party AI tools in connection with this lawsuit" is "DENIED, as the information sought is not discoverable. See Fed. R. Civ. P. 26(b)(3)(A) ... Moreover, it is not relevant, or, even if marginally relevant, is not proportional."
Footnote 3 (p.10): "Notably, the Court previously confirmed that Defendants have no evidence of Plaintiff having violated the protective order by uploading documents marked confidential onto an AI platform. (ECF No. 93, PageID.1002.) ... Defendants' preoccupation with Plaintiff's use of AI needs to abate."

p.11, work product and the waiver standard:
"To the extent Defendants ask the Court to "[o]verrule[] Plaintiff's attorney-client privilege and work-product objections to the AI materials," or alternatively, "if the Court sustains any privilege or protection as to any item, require Plaintiff, within seven days, to serve a Rule 26(b)(5)(A)-compliant privilege log[,]" the request is DENIED. Even if this information were discoverable, it is subject to protection under the work-product doctrine, which Plaintiff is permitted to assert."
Authority: Anderson v. Furst, 2019 WL 2284731, *4 (E.D. Mich. May 29, 2019) (Patti, M.J.) ("Plaintiff, as a pro se litigant, has a right to assert work product protection over such material.").
"Moreover, to the extent Defendants argue that Plaintiff waived the work-product protection by using ChatGPT, the work-product waiver has to be a waiver to an adversary or in a way likely to get in an adversary's hand." (citing In re Columbia/HCA, 293 F.3d 289, 306 n.28 (6th Cir. 2002), and AT&T, 642 F.2d 1285, 1299 (D.C. Cir. 1980): "while the mere showing of a voluntary disclosure to a third person will generally suffice to show waiver of the attorney-client privilege, it should not suffice in itself for waiver of the work product privilege.")

p.12, "tools, not persons":
"And ChatGPT (and other generative AI programs) are tools, not persons, even if they may have administrators somewhere in the background."
Then the court quotes the plaintiff's brief: "As Plaintiff noted in her response, Defendants' motion "asks the Court to compel Plaintiff's internal analysis and mental impressions-i.e., her thought process- ... At its core, Defendants' request is a fishing expedition. . . ." (ECF No. 86, PageID.917.)" The Court agrees with Plaintiff that the pursuit "is "a distraction from the merits of this case[,]"" and that Defendants' theory, "supported by no case law but only a Law360 article posing rhetorical questions," "would nullify work-product protection in nearly every modern drafting environment, a result no court has endorsed." (continues p.13; ECF 86, PageID.920, 930)
Footnote 4: "But as Plaintiff points out, "no cited case orders the production of what Defendants seek here: a litigant's internal mental impressions reformatted through software." (ECF No. 86, PageID.933.)"

p.13: the request for HIPAA releases is GRANTED.
p.14, close: "In the end, both sides of this dispute seek to obtain each other's thought processes, while shielding their opponent from discovery of their own. The Court will uphold the protections afforded the thought processes and litigation strategies of both sides and will order production of neither."
Footnote 5: Rule 72(a) fourteen-day objection notice.

Later history (docket 69138027, last updated Nov. 29, 2026 per the page): ECF 124 (19 Oct 2026) Drain opinion granting summary judgment for defendants; ECF 125 judgment. In the entries I scanned I saw no review or reversal of ECF 94. I did not check every entry for a post-judgment appeal.

Proskauer quotes (from `warner/proskauer.txt`):
- "a federal magistrate judge in the Eastern District of Michigan reached the opposite conclusion in the civil case Warner v. Gilbarco, Inc., denying a motion to compel discovery of a pro se plaintiff's use of AI tools such as ChatGPT and holding that such materials are protected under the work-product doctrine despite the third-party operator potentially having access."
- "Magistrate Judge Anthony P. Patti denied the defendants' motion to compel AI-related materials".
- It also quotes "to an adversary or in a way likely to get in an adversary's hand", "tools, not persons, even if they may have administrators somewhere in the background", "internal analysis and mental impressions-i.e., her thought process", "would nullify work-product protection in nearly every modern drafting environment, a result no court has endorsed", and "no evidence of Plaintiff having violated the protective order by uploading documents marked confidential onto an AI platform". Each of these matches the opinion exactly.

### 4. Evidence sheet versus this source

No sheet entry for Warner or Proskauer. The task's specific points, verified against the primary:
- Waiver standard "to an adversary or in a way likely to get in an adversary's hand": VERIFIED, p.11 (applies to work-product waiver, not attorney-client privilege).
- "ChatGPT (and other generative AI programs) are tools, not persons": VERIFIED, p.12, with the added clause "even if they may have administrators somewhere in the background".
- Posture: civil employment discovery dispute, pro se plaintiff, motion to compel and motion for sanctions; magistrate judge order on referral; 10 Feb 2026; ECF 94.
- Doctrine: work product only. The word "privilege" appears in the court's own analysis only in the quoted request, the contrast with attorney-client waiver in the AT&T quotation, and earlier unrelated report text; attorney-client privilege is not applied.

### 5. Problems found

Proskauer versus the primary:
- "The court characterized defendants' request as a "fishing expedition" that was "untethered from Rule 26 relevance"": both "fishing expedition" and "untethered from Rule 26 relevance" are in the opinion (p.12), but both sit inside the court's quotation of the plaintiff's response brief (ECF No. 86, PageID.917: "...speculation about what might exist in Plaintiff's internal drafting process, untethered from Rule 26 relevance ... At its core, Defendants' request is a fishing expedition."). They are the plaintiff's words, not the court's characterisation, although the court then says "the Court agrees with Plaintiff" on "a distraction from the merits" and on "nullify". The court's own relevance language is "not relevant, or, even if marginally relevant, is not proportional" (p.10).
- The court makes no express finding that the plaintiff "was preparing materials in anticipation of litigation", contrary to a gloss in the alert.
- "The Heppner and Warner decisions, issued the same day": Warner was written 10 Feb 2026; Heppner's oral ruling was 10 Feb and its written Memorandum 17 Feb 2026.
- "based on its terms of service" (Heppner): the alert's gloss; the opinion rests on the privacy policy and third-party sharing, and on the absence of an attorney.
- The alert omits that the motion to compel was first held untimely and that the HIPAA releases request was granted.
- The parenthetical "(presumably in this case the free version ...)" is the alert's speculation; the opinion says nothing about which ChatGPT tier the plaintiff used.

Other:
- Charlotin's summary of Warner adds "(and attorney-client privilege where applicable)"; unsupported by the opinion (work product only).
- The HLR blog's use of Warner is addressed in S2.2.
- The reasoning is that of a magistrate judge on a discovery referral; it is persuasive, not binding, and later opinions (Morgan, Tate, Assini, Tym) cite it that way.

### 6. Open items

- Docket not audited for any Rule 72(a) objection to ECF 94 or appeal after the 19 Oct 2026 summary judgment.
- CourtListener docket 69138027 was a "last updated Nov. 29, 2026" snapshot; entries after that date not seen.

---

## S2.6 Other US decisions on generative-AI use and privilege or work-product waiver, through mid-December 2026

Method: web searches (as of 2026-12-10), the Charlotin "AI Discovery" database (last updated 7 Dec 2026 per the page; 19 decisions, 18 US), the Crowell tracker (04.23.26), and the lead articles listed at the end. Where a primary opinion was downloadable I read it; commentary and databases were used only to find leads. A December 2026 search turned up no new November-December privilege or waiver decision beyond what is listed.

Bottom line from what I read: I found no appellate decision and no ruling squarely on attorney-client privilege for a lawyer-client communication through an AI tool beyond Heppner. Every post-Heppner ruling I read is a district, magistrate or state trial-level discovery, sealing or protective-order ruling. Most are work-product rulings for pro se parties or experts.

### Table of rulings (primary opinion read: YES unless stated)

| Case | Court | Date | Docket | One-sentence holding | URL read | Primary read? |
|---|---|---|---|---|---|---|
| Warner v. Gilbarco, Inc. | E.D. Mich. (M.J. Patti) | 10 Feb 2026 | 2:24-cv-12333, ECF 94 | Request for discovery of a pro se plaintiff's AI use denied; work product not waived by using ChatGPT absent disclosure to an adversary. | storage.courtlistener.com mied.379552.94.0.pdf | YES |
| United States v. Heppner | S.D.N.Y. (Rakoff, J.) | 17 Feb 2026 (oral 10 Feb) | 25 Cr. 503, ECF 27 | AI Documents from a consumer Claude account used by a represented defendant on his own are neither privileged nor work product. | see S2.1 | YES (OCR plus image checks) |
| Morgan v. V2X, Inc. | D. Colo. (M.J. Dominguez Braswell) | 30 Mar 2026 | 1:25-cv-01991-SKC-MDB, Doc. 65 | A pro se plaintiff's AI prompts and outputs are work product; using a public AI tool that collects data does not automatically waive; Heppner distinguished. | websitedc.s3.amazonaws.com/documents/Morgan_v._V2X_USA_30_March_2026.pdf; cases.justia.com copy | YES (two copies) |
| Tym v. Cerno | D.N.M. (M.J. Rozzoni) | 22 Apr 2026 | 1:25-cv-00498-JCH-JMR, Doc. 46 | Adopts Morgan "at this time and for this case only": a plaintiff's generative-AI interactions for filings or hearings are shielded as work product. | websitedc.s3.amazonaws.com/documents/Tym_v._Cerno_USA_22_April_2026.pdf | YES |
| Tate Group Automotive v. Legacy Automotive Capital | Texas Business Court, Eleventh Division (Judge Dorfman) | 3 Jun 2026 | Cause No. 25-BC11B-0020 | Chat logs protected as work product under Tex. R. Civ. P. 192.5(a)(1); court agrees with Warner and Morgan and disagrees with Heppner; limited in camera-based production ordered. | websitedc.s3.amazonaws.com/documents/Tate_Group_v._LEgacy_USA_3_June_2026.pdf | YES |
| Assini v. Hayward | N.Y. Sup. Ct., Nassau Co. (Fischer, J.) | 4 Jun 2026 | Index No. 607683/2024; 2026 NY Slip Op 26086 | Pro se defendant's motion to quash a subpoena to OpenAI for his prompts and outputs granted, finding Morgan persuasive (CPLR 3101(d)). | nycourts.gov/reporter/current/3dseries/2026/2026_26086.shtml | YES (official reporter copy; marked uncorrected) |
| Shealy v. Seaside Investments, LLC | Mass. Super. Ct., Suffolk, BLS2 (Squires-Lee, J.) | June 2026 (date line "June ___, 2026"; exact day unresolved) | Civ. A. No. 2684CV00799-BLS2 | "as a matter of first impression, neither the queries of AI programs for legal assistance by a party's romantic partner nor the AI output are protected from disclosure under the work product doctrine unless performed at the direction of counsel"; motion to compel allowed. | masslawyersweekly.com/files/2026/07/09-070-26.pdf | YES (hosted copy only; no court-site copy) |
| Villanueva v. Las Vegas Metropolitan Police Dep't | D. Nev. (Traum, J.) | 29 Sep 2026 | 2:24-cv-00125-ART-DJA, Doc. 112 | Order on objections about plaintiff's expert's ChatGPT history log: case summaries the expert "considered" are discoverable under Rule 26(a)(2)(B)(ii); deposition-outline and draft-report portions protected; and "any privileged information is not waived by Melton's use of the program" because "ChatGPT is not a person". | lexvisio.com/rtd/doc/1/2026/5090-villanueva_v_las_vegas_metropolita_police_department.pdf | YES (a third-party copy of the Justia-dockets PDF) |
| Fry v. Fry | E.D. Pa. (Marston, J.) | 27 Aug 2026 | 26-cv-3469-KSM, Doc. 61 | A Hague Convention child-return case on a renewed motion to seal, granted in part and denied in part: information uploaded to non-enterprise Claude is not private; cites Heppner (fn 4). It is a sealing decision, not a privilege or work-product ruling. | websitedc.s3.amazonaws.com/documents/Fry_v._Fry_USa_27_August_2026.pdf | YES |
| Fontainebleau Florida Hotel, LLC v. Botach | S.D. Fla. (M.J. Elfenbein) | 21 Oct 2026 | 25-CV-20251-KUNTZ/Elfenbein, ECF 289 ("Second Order After Discovery Hearing") | Heppner persuasive insofar as independently generated AI communications do not automatically become work product merely because counsel represents the user, but not read as a categorical rule; document-specific work-product claims remain with a privilege log; limited Rule 45 subpoenas to four AI providers allowed. | damiencharlotin.com/documents/3309/2026-10-21-fontainebleau-florida-hotel-v-botach.pdf | YES (ECF 322 of 6 Nov 2026 not read) |

Selected primary quotes (exact; page = printed page in the cited copy):
- Morgan, pp.7-8: "The Heppner decision is of course not binding on this Court, but even if it were, the case is distinguishable for at least two reasons. First, Heppner was a criminal matter ... Second, in Heppner, there was a gap between the party and the attorney because the defendant acted entirely apart from his lawyer. No such gap exists in the pro se context. A pro se litigant is simultaneously the party and the advocate."
- Morgan, p.8: "Here, like in Warner v. Gilbarco, Inc., ... Plaintiff can assert work product protections in connection with his AI use. It is true that AI systems like ChatGPT, Claude, Gemini, and others widely available to the public, collect user data for training and other purposes. But in this Court's estimation, that does not eliminate all expectations of privacy or automatically waive protections."
- Morgan, p.10: "In any event, work product protections are typically waived by disclosure to an adversary, or in circumstances that substantially increase the likelihood that an adversary will obtain the materials." and "Thus, AI interactions do not automatically compromise work product protections."
- Morgan, pp.14-16: the protective-order language bars confidential input to any AI platform "unless the AI provider is contractually prohibited from: (1) storing or using inputs to train or improve its model; and (2) disclosing inputs to any third party except where such disclosure is essential to facilitating delivery of the service"; the plaintiff must disclose the AI tool's name within 10 days (p.16). The two Morgan copies (S3 and cases.justia.com) were compared by token diff (ratio 0.9769): the only differences are ECF header/footer stamps; the body text is identical.
- Tate, p.1 to 4: the court "agrees with the analysis and reasoning in the cases cited by Plaintiff: Warner ... and Morgan v. V2X, Inc., 2026 WL 864223, at *3-5"; "the Court disagrees with the primary authority cited by Defendants in support of waiver, United States v. Heppner, 2026 WL 436479"; "The issue presented is a novel one, as evidenced by the fact that all case law authorities cited by the parties date from 2026." Texas Rule 192.5(a)(1) "differs" from the federal standard. A document-number-based production schedule: Document #81 pp. 198-218, 260-283, 287-309 and 311-331 must be produced and the rest may be withheld; plaintiff must disclose by Bates number discovery materials shared with ChatGPT. The entry is an informal "COURT MINUTE ENTRY REGARDING CHATGPT MATERIALS IN CAMERA REVIEW" with leave to move to quash or reconsider.
- Shealy: "AI is a tool not a person." It distinguishes Morgan and Warner as pro se and says the case "is more akin to United States v. Heppner, 820 F. Supp. 3d 292". Date unresolved: the opinion's date line reads "June ___, 2026", production is due "on or before June 23, 2026", a footnote says Wikipedia was "last visited June 15, 2026", a Nixon Peabody item says June 16, and Charlotin says 1 June.
- Fontainebleau: "The Court finds Heppner persuasive insofar as it recognizes that independently generated AI communications do not automatically become protected work product merely because counsel represents the user. At the same time, the Court does not read Heppner as establishing that all materials independently prepared by a represented party are categorically unprotected." and "Neither decision establishes a categorical rule governing all AI communications."
- Villanueva, pp.10-11: "Plaintiff also objects to the extent that there was any finding that privilege was waived by Melton's usage of ChatGPT. (ECF No. 70 at 7). It appears that Judge Albregts did not reach a decision on whether the log was privileged, and if so, if any such privilege was waived by Melton's disclosure of information to ChatGPT. (See ECF No. 69 at 22-23). Because ChatGPT is not a person, but was an application used in this instance as a research, drafting, and editing program, the Court finds that any privileged information is not waived by Melton's use of the program." Context: it is an expert-discovery order reviewing a magistrate judge's Dec 23, 2025 bench rulings, with in camera review; the magistrate had not decided privilege or waiver.
- Fry, fn 4 (p.5): "Petitioner disclosed to the Court that he had uploaded his redacted documents to non-enterprise versions of Claude and Claude CoWork, products by third-party company Anthropic, in preparing his motion. As such, the Court finds that the full sealing of any document is not appropriate. Documents and information uploaded to Claude are processed on Anthropic's servers, and Anthropic's data privacy and data training pages make clear that such information is not private. ... see also United States v. Heppner, 820 F. Supp. 3d 292, 296 (S.D.N.Y. 2026) (holding that communications with Claude are not privileged due, in part, to Claude's privacy policy). As such, it would be inappropriate for the Court to seal a document that has already been provided to a private, for-profit research and artificial intelligence company."

### Access log for S2.6 files

| Item | URL | Status | Bytes | sha256 | Local path |
|---|---|---|---|---|---|
| Morgan (S3) | https://websitedc.s3.amazonaws.com/documents/Morgan_v._V2X_USA_30_March_2026.pdf | 200 | 319,747 | e871a71de153c8da84b1230c9e7b26952af1d5c9d1bf92909db520a3e8d1db71 | morgan/websitedc.pdf (+ .txt 34,454 bytes) |
| Morgan (Justia) | https://cases.justia.com/federal/district-courts/colorado/codce/1:2025cv01991/245077/65/0.pdf | 200 | 320,736 | 1f7ade1192a8e077e4c53bab1e47f3179c20820d0be3c7ef76b1fb99972ac284 | morgan/justia65.pdf (+ .txt 32,432 bytes) |
| Tate | https://websitedc.s3.amazonaws.com/documents/Tate_Group_v._LEgacy_USA_3_June_2026.pdf | 200 | 170,101 | 6700a8c3de21f66d69309c49f985cb7a8de398a46cefb8d7245686192b9fe2de | tate/websitedc.pdf (+ .txt 9,185 bytes); "Copy from re:SearchTX", native text, 4 pages |
| Assini | https://www.nycourts.gov/reporter/current/3dseries/2026/2026_26086.shtml | 200 | 20,450 | 6b9fb13dd0cad6008ff466305043760a8f2000e8b09fbafba01acc27732a82b6 | assini/nycourts.html (+ .txt 14,059 bytes) |
| Shealy | https://masslawyersweekly.com/files/2026/07/09-070-26.pdf | 200 | 291,116 | 811afba49e38db7aedd3f525782fe5edd42559ed6876be67142ed53373c9f306 | shealy/mlw.pdf (+ .txt 14,162 bytes); 7 pages |
| Tym | https://websitedc.s3.amazonaws.com/documents/Tym_v._Cerno_USA_22_April_2026.pdf | 200 | 158,660 | 72f0191434f963a3f4b42939c2e7bab18e7eea761babba6df7f3b82df64fd61c | tym/s3.pdf (+ .txt 3,233 bytes); 2 pages |
| Fontainebleau | https://www.damiencharlotin.com/documents/3309/2026-10-21-fontainebleau-florida-hotel-v-botach.pdf | 200 | 298,925 | 51b27c792f5398e4f91529f1b655fe1a10e48ed88aa0b902d05f448e7a06b60e | fontainebleau/charlotin289.pdf (+ .txt 59,469 bytes); 25 pages, ECF 289 stamped |
| Villanueva | https://www.lexvisio.com/rtd/doc/1/2026/5090-villanueva_v_las_vegas_metropolita_police_department.pdf | 200 | 215,119 | fd856e86d80184c7732f030279363c78039621005fe46506f78822ff5ccb6d9b | villanueva/lexvisio.pdf (+ .txt 41,127 bytes); 19 pages, producer dockets.justia.com |
| Fry | https://websitedc.s3.amazonaws.com/documents/Fry_v._Fry_USa_27_August_2026.pdf | 200 | 239,425 | 68b32417b996c86ac46ecc4fdc5285183901704ddd94cbea77a2bd02b58de522 | fry/s3.pdf (+ .txt 24,010 bytes); 10 pages |
| Crowell tracker (lead) | Crowell page, 04.23.26 | 200 | 512,715 | 2a55d21bc1219d5d59f582a03d489eb805cc94f0cce2d7a8c15caf930f400b8d | leads/crowell.html |
| Charlotin "AI Discovery" database (lead) | damiencharlotin.com | 200 | 52,560 | 59ae9009a7977495437377ebf6d7bdd37f0cfc80c465192561a9e67ed5911c19 | leads/charlotin.html |
| Baker Donelson (lead, not read) | Baker Donelson page | 200 | 155,697 | ef8065e2bf580c4a5f3ff35ef9f2378d0b10f0456f53af59e8f24172af052290 | leads/bakerdonelson.html |

The Justia dockets/cases URLs for Assini, Fontainebleau, Villanueva and Warner returned 403 and were not used.

Source class labels: Morgan (both copies) PRIMARY, shown identical by comparison; Tate PRIMARY (copy from re:SearchTX); Assini PRIMARY (official reporter copy, marked uncorrected); Tym PRIMARY; Fontainebleau PRIMARY (court-stamped ECF 289 hosted by Charlotin, i.e. a hosted copy, not a court-site copy); Villanueva FAITHFUL COPY of the Justia-dockets PDF hosted by a third party (status: not shown identical to a court-site copy); Fry PRIMARY (S3-hosted copy with Justia-dockets producer metadata); Shealy a hosted copy through Massachusetts Lawyers Weekly (not shown identical to a court copy).

### Leads that I did NOT read as primary (labelled "lead, primary not read")

- Conservation Law Foundation v. Equilon/Shell Oil (D. Conn.; 18 May 2026 magistrate order, 20 Nov 2026 district-judge affirmance): expert AI prompts discoverable; an expert-methodology issue, not a privilege holding (Charlotin lead).
- Smothermon v. Hodge (D. Nev., 16 Nov 2026): expert AI-use interrogatory (lead).
- Dunn v. LexisNexis Risk Solutions (D. Colo., 31 Aug 2026), Jeffries v. Harcros Chemicals (D. Kan., 25 Mar 2026), Airbnb v. Tillman (D. Kan., 2 Dec 2026): protective-order restrictions on AI (leads).
- Jones v. Delta Air Lines (E.D. Mich., 22 Apr 2026): AI use during a deposition barred (lead).
- United States v. Zhuo (N.D.N.Y., 2 Apr 2026): Charlotin marks "Implied" that "associated legal advice is not covered by privilege" (lead only; unverified).
- A UK decision (Munir, 17 Nov 2025): not US, excluded.
- Charlotin's summaries are partly AI-generated ("Summary by GPT-5") and unreliable (see errors listed under S2.1 and S2.5).
- Commentary leads seen in searches and not read: Cleary, Ropes & Gray (25 Mar 2026), Brownstein, Maynard Nexsen, Hunton (15 Oct 2026), ediscoverytoday (12 Oct 2026), The Expert Record, Volokh/Reason (1 Oct 2026), Reed Smith (1 Sep 2026), AI For Lawyers substack (25 Oct 2026).

### Problems found (S2.6)

- Shealy is the main counterexample to "consistently ... not automatically", and the pro se versus represented-party line (Morgan vs Shealy and Fontainebleau) is where the post-Heppner rulings actually diverge on the record I read.
- Several rulings that commentary lumps with privilege are about different things: Villanueva (expert discovery; privilege not decided by the magistrate), Fry (sealing), Morgan and Airbnb/Dunn/Jeffries (protective orders).
- Tate expressly disagrees with Heppner but under a state rule (Tex. R. Civ. P. 192.5(a)(1)) and on work product, not attorney-client privilege.
- Date discrepancies for Shealy (see above) and no court-site copy.

### Open items (S2.6)

- Fontainebleau ECF 322 (6 Nov 2026) not read.
- Shealy: no court-site copy; exact decision date unresolved.
- Villanueva: the magistrate judge's Dec 23, 2025 bench rulings (ECF 69) were not read.
- Conservation Law Foundation, Smothermon, Dunn, Jeffries, Airbnb, Jones, Zhuo: not read as primary.
- No appellate decision found through 10 Dec 2026; I cannot rule out one not indexed by the sources I searched.

---

## Cross-source summary of open items

1. Heppner hearing transcript (ECF 30): PACER-restricted, not obtained.
2. No native-text copy of ECF 27; OCR plus visual checks used; pages 1 and 11 unviewed.
3. RECAP ids 652137 versus 652138: unconfirmed relationship.
4. Shealy: no court-site copy; date unresolved.
5. Fontainebleau ECF 322: not read.
6. Warner docket: not scanned for post-judgment review of ECF 94.
7. Leads in S2.6 not read as primary.
8. No appellate decision found.

---

## 30-second summary

Heppner (S.D.N.Y., Rakoff, memo of 17 Feb 2026, oral ruling 10 Feb) holds that about thirty-one documents a represented defendant wrote in a publicly available Claude account, on his own, were neither privileged nor work product: Claude is not a lawyer, the exchange was not confidential given Anthropic's privacy policy, no legal advice was sought from Claude, and the documents were not prepared at counsel's behest. It does not address enterprise or zero-retention tools, and its counsel-directed-use passage is hedged dictum ("might arguably"). The only machine text of the primary comes from an OCR layer on Akin Gump's PDF; all other copies, including both CourtListener ids (652137 and 652138, identical bytes; the real docket is 71872024), are scans. Gibson Dunn's "result may have been different" and Bloomberg's "court distinguished ... enterprise-grade platforms ... zero-retention" are not in the opinion, and HLR's "only if" overstates it; Bloomberg's "consistently" ignores Shealy. Warner (E.D. Mich., Magistrate Judge Patti, 10 Feb 2026) is a work-product discovery order for a pro se plaintiff, with the waiver standard and the "tools, not persons" sentence verified exactly and the HLR "reformatted though software" phrase actually being the plaintiff's. Everything after Heppner that I read is a district, magistrate or state trial-level order, none appellate, and none squarely an attorney-client privilege ruling on lawyer-client AI use.
