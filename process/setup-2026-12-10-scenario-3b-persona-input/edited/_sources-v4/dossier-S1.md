# Source dossier S1

Group S1, five sources. Prepared 2026-12-10 by a research assistant for the editor. No persona text was read, written or edited.

Conventions. SRC = `/tmp/claude-1000/-home-micha-dev-ai-ap-outcomes/59eb1f56-6fae-45bf-ab3e-064d1d84cf08/scratchpad/src/`. Local paths below are relative to SRC. Retrieval date for every file: 2026-12-10. "Tool" is `curl` unless stated. Every quote line is a blockquote ending in `(src: <file>)`, naming the extracted text file in SRC from which the words were taken; a script then checked each quote against that file (result recorded in the final section). Quotes are verbatim after whitespace collapse and quote-mark typography; "..." marks an omission I made. Classes: PRIMARY, FAITHFUL MIRROR (identical, shown by comparison), SECONDARY.

---

## 1. ABA Formal Opinion 512, Generative Artificial Intelligence Tools (29 July 2024)

### 1.1 Identification

- Title: Formal Opinion 512, "Generative Artificial Intelligence Tools". Issuer: ABA Standing Committee on Ethics and Professional Responsibility. Date on the face of the opinion: July 29, 2024. 15 pages. PDF metadata: Title "Formal Opinion 512", Subject "Generative Artificial Intelligence Tools (July 29, 2024)".
- Canonical URL: https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf (HTTP 403 Cloudflare to automated fetches, today).
- Class of each copy:
  - Internet Archive `id_` captures of the ABA URL (2024-08-01, 2025-12-13, 2026-01-14): PRIMARY (archived bytes of the ABA-hosted file). All three are byte-identical to each other.
  - LawNext PDF: FAITHFUL MIRROR. Byte-identical (same sha256) to the ABA-hosted file as archived.
  - American College of Bankruptcy PDF: FAITHFUL MIRROR. Different bytes, extracted text identical.
  - LexisNexis slides: SECONDARY, not a copy of the opinion. Sedona file: cover only, unusable.
- Status: an ABA ethics opinion. It is guidance on the Model Rules, not binding law in any state.

### 1.2 Access log

| URL | Status / tool | Retrieved | Bytes | sha256 | Local path |
|---|---|---|---|---|---|
| https://www.lawnext.com/wp-content/uploads/2024/07/aba-formal-opinion-512.pdf | 200, curl | 2026-12-10 | 370,904 | f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f | aba512/lawnext.pdf |
| Wayback id_ capture 2024-08-01 05:59:24 of the ABA PDF URL | 200, curl | 2026-12-10 | 370,904 | f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f | aba512/ia_20240801055924.pdf |
| Wayback id_ capture 2025-12-13 00:08:57 of the ABA PDF URL | 200, curl | 2026-12-10 | 370,904 | f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f | aba512/ia_20251213000857.pdf |
| Wayback id_ capture 2026-01-14 01:17:44 of the ABA PDF URL | 200, curl | 2026-12-10 | 370,904 | f6c42f21ad74128c882c21cec9230b7be1b12c009ee25f8bf7848ffcb3ff031f | aba512/ia_20260114011744.pdf |
| https://www.americancollegeofbankruptcy.com/file.cfm/19/docs/panel%205%20-%20aba%20formal-opinion-512.pdf | 200, curl | 2026-12-10 | 343,841 | ad6f81f32f5fa01c644c6b58795c8f73528b006693fd60a0579082182ef0fed3 | aba512/acb.pdf |
| (text, `pdftotext -layout` of lawnext.pdf) | pdftotext | 2026-12-10 | 59,439 | 8c8e8242715775b1aa16ff8ea9fadf65b6faa08b3be159edfa1dcbfbbba99130 | aba512/lawnext.txt |
| (text of ia_20240801055924.pdf) | pdftotext | 2026-12-10 | 59,439 | 8c8e8242715775b1aa16ff8ea9fadf65b6faa08b3be159edfa1dcbfbbba99130 | aba512/ia_20240801.txt |
| (text of acb.pdf) | pdftotext | 2026-12-10 | 59,439 | 8c8e8242715775b1aa16ff8ea9fadf65b6faa08b3be159edfa1dcbfbbba99130 | aba512/acb.txt |
| Sedona copy (cover only) | 200, curl | 2026-12-10 | 118,979 | ba73ed2eb3f970bf6b779cffd17e5c72c8c78f9abbd35b4eea2e89aaa00e9f05 | aba512/sedona.pdf (text: sedona.txt, 388 bytes, no body) |
| LexisNexis slides | 200, curl | 2026-12-10 | 856,431 | 6e9d093c2a7689b0a4571a49c8fe39cfdddc37bf8c09980aed4b36f4b406a9ab | aba512/lexis.pdf (text: lexis.txt, 12,091 bytes) |
| ABA PDF URL direct | 403 Cloudflare, curl | 2026-12-10 | 5,473 | 9f5c6998e3c75a53d3ecfecc359ad76c65f9d28ab6f36ce3dc20b0bf6379caaa | aba512/aba_direct.pdf (an HTML block page) |
| ABA opinion landing page direct | 403 Cloudflare, curl | 2026-12-10 | 5,373 | 142716f950ac6596c5e96b762ca57d8118a86de66fc3d19cf221518edbdb6e6b | aba512/aba_page.html |
| Wayback CDX listing for the ABA PDF URL | 200, curl | 2026-12-10 | 15,914 | 51f6c51c...72a1defc (prefix and suffix only recorded) | aba512/cdx.txt |

Comparison. The three Wayback PDFs, and LawNext, share one sha256, so the LawNext copy is byte-identical to the ABA-hosted file as archived by the Internet Archive on 2024-08-01, 2025-12-13 and 2026-01-14. The extracted text of LawNext, the 2024-08-01 capture and the ACB copy is identical (same sha256 `8c8e8242...ba99130`, 794 lines). Some other Wayback captures were Cloudflare 403 pages or an ABA outage notice (publish date "December 4, 2026", "high volume of AI-powered malicious activity"); I deleted those and they are not evidence about the opinion.

Page map used for locators (page of the PDF, by line range of `lawnext.txt`): p1 lines 1-50, p2 51-107, p3 108-166, p4 167-221, p5 222-282, p6 283-339, p7 340-393, p8 394-447, p9 448-501, p10 502-555, p11 556-608, p12 609-664, p13 665-717, p14 718-770, p15 771-end.

### 1.3 Quote bank

Header (p1)

> AMERICAN BAR ASSOCIATION STANDING COMMITTEE ON ETHICS AND PROFESSIONAL RESPONSIBILITY (src: aba512/lawnext.txt)

> Formal Opinion 512 July 29, 2024 Generative Artificial Intelligence Tools (src: aba512/lawnext.txt)

Opening summary (p1)

> To ensure clients are protected, lawyers using generative artificial intelligence tools must fully consider their applicable ethical obligations, including their duties to provide competent legal representation, to protect client information, to communicate with clients, to supervise their employees and agents, to advance only meritorious claims and contentions, to ensure candor toward the tribunal, and to charge reasonable fees. (src: aba512/lawnext.txt)

Self-learning tools, definition (p1)

> Some GAI tools are described as "self-learning," meaning they will learn from themselves as they cull more data. (src: aba512/lawnext.txt)

Footnote 4 (p2) and footnote 5. Footnote 4 says which version of the Model Rules the opinion rests on: "as amended by the ABA House of Delegates through August 2023". The opinion's date is July 29, 2024. So the opinion is dated 11 months after the Model Rules version it says it relies on.

> This opinion is based on the ABA Model Rules of Professional Conduct as amended by the ABA House of Delegates through August 2023. The Opinion addresses several imminent ethics issues associated with the use of GAI, but additional issues may surface, including those found in Model Rule 7.1 ("Communications Concerning a Lawyer's Services"), Model Rule 1.7 ("Conflict of Interest: Current Clients"), and Model Rule 1.9 ("Duties to Former Clients"). (src: aba512/lawnext.txt)

> Accordingly, lawyers should consider all rules before using GAI tools. (src: aba512/lawnext.txt)

> MODEL RULES OF PROF'L CONDUCT R. 1.1 (2023) [hereinafter MODEL RULES]. (src: aba512/lawnext.txt)

Moving target (p2)

> It is anticipated that this Committee and state and local bar association ethics committees will likely offer updated guidance on professional conduct issues relevant to specific GAI tools as they develop. (src: aba512/lawnext.txt)

Competence, Rule 1.1 (Part II.A, pp2-5)

> To competently use a GAI tool in a client representation, lawyers need not become GAI experts. Rather, lawyers must have a reasonable understanding of the capabilities and limitations of the specific GAI technology that the lawyer might use. (src: aba512/lawnext.txt)

> Some GAI tools are also prone to "hallucinations," providing ostensibly plausible responses that have no basis in fact or reality. (src: aba512/lawnext.txt)

> Therefore, a lawyer's reliance on, or submission of, a GAI tool's output—without an appropriate degree of independent verification or review of its output—could violate the duty to provide competent representation as required by Model Rule 1.1. (src: aba512/lawnext.txt)

> lawyers may not abdicate their responsibilities by relying solely on a GAI tool to perform tasks that call for the exercise of professional judgment. (src: aba512/lawnext.txt)

> In short, regardless of the level of review the lawyer selects, the lawyer is fully responsible for the work on behalf of the client. (src: aba512/lawnext.txt)

> The appropriate amount of independent verification or review required to satisfy Rule 1.1 will necessarily depend on the GAI tool and the specific task (src: aba512/lawnext.txt)

Footnote 14 (p3) cites a hallucination-rate study. It cites Magesh et al. (June 26, 2024), not Dahl et al.

> hallucinate between 17% and 33% of the time (src: aba512/lawnext.txt)

Confidentiality, Rule 1.6 (Part II.B, pp6-7)

> Before lawyers input information relating to the representation of a client into a GAI tool, they must evaluate the risks that the information will be disclosed to or accessed by others outside the firm. (src: aba512/lawnext.txt)

> Self-learning GAI tools into which lawyers input information relating to the representation, by their very nature, raise the risk that information relating to one client's representation may be disclosed improperly, even if the tool is used exclusively by lawyers at the same firm. (src: aba512/lawnext.txt)

Informed consent for a self-learning tool (p7, with footnote 34 on "GAI tool"). This is the exact passage on when informed consent is required.

> Accordingly, because many of today's self-learning GAI tools are designed so that their output could lead directly or indirectly to the disclosure of information relating to the representation of a client, a client's informed consent is required prior to inputting information relating to the representation into such a GAI tool. (src: aba512/lawnext.txt)

> This conclusion is based on the risks and capabilities of GAI tools as of the publication of this opinion. As the technology develops, the risks may change in ways that would alter our conclusion. (src: aba512/lawnext.txt)

> To obtain informed consent when using a GAI tool, merely adding general, boiler-plate provisions to engagement letters purporting to authorize the lawyer to use GAI is not sufficient. (src: aba512/lawnext.txt)

> As a baseline, all lawyers should read and understand the Terms of Use, privacy policy, and related contractual terms and policies of any GAI tool they use to learn who has access to the information that the lawyer inputs into the tool or consult with a colleague or external expert who has read and analyzed those terms and policies. (src: aba512/lawnext.txt)

> As an example, if a lawyer is using the tool for idea generation in a manner that does not require inputting information relating to the representation, client informed consent would not be necessary. (src: aba512/lawnext.txt)

Footnotes 27 and 29 cite Rule 1.6(c) and Rule 1.6 comment [18].

Communication, Rule 1.4 (Part II.C, pp8-9)

> reasonably consult with the client about the means by which the client's objectives are to be accomplished (src: aba512/lawnext.txt)

> to the extent reasonably necessary to permit a client to make an informed decision regarding the representation (src: aba512/lawnext.txt)

> The facts of each case will determine whether Model Rule 1.4 requires lawyers to disclose their GAI practices to clients or obtain their informed consent to use a particular GAI tool. Depending on the circumstances, client disclosure may be unnecessary. (src: aba512/lawnext.txt)

> Of course, lawyers must disclose their GAI practices if asked by a client how they conducted their work, or whether GAI technologies were employed in doing so, or if the client expressly requires disclosure under the terms of the engagement agreement or the client's outside counsel guidelines. (src: aba512/lawnext.txt)

Candor (Part II.D, pp9-10)

> Model Rules 3.1, 3.3, and 8.4(c) may be implicated by certain uses. (src: aba512/lawnext.txt)

> Even an unintentional misstatement to a court can involve a misrepresentation under Rule 8.4(c). Therefore, output from a GAI tool must be carefully reviewed to ensure that the assertions made to the court are not false. (src: aba512/lawnext.txt)

> Some courts have responded by requiring lawyers to disclose their use of GAI. (src: aba512/lawnext.txt)

Supervision, Rules 5.1 and 5.3 (Part II.E, pp10-11)

> Managerial lawyers must establish clear policies regarding the law firm's permissible use of GAI, and supervisory lawyers must make reasonable efforts to ensure that the firm's lawyers and nonlawyers comply with their professional obligations when using GAI tools. (src: aba512/lawnext.txt)

> reasonable efforts to ensure that (src: aba512/lawnext.txt)

> These concepts also apply to GAI providers and tools. (src: aba512/lawnext.txt)

Fees, Rule 1.5 (Part II.F, pp11-14)

> lawyers who bill clients an hourly rate for time spent on a matter must bill for their actual time. (src: aba512/lawnext.txt)

> A fee charged for which little or no work was performed is an unreasonable fee. (src: aba512/lawnext.txt)

> To the extent a particular tool or service functions similarly to equipping and maintaining a legal practice, a lawyer should consider its cost to be overhead and not charge the client for its cost absent a contrary disclosure to the client in advance. (src: aba512/lawnext.txt)

> a lawyer may not charge a client to learn about how to use a GAI tool or service that the lawyer will regularly use for clients because lawyers must maintain competence in the tools they use (src: aba512/lawnext.txt)

Privilege, waiver, work product: full-text search, case-insensitive, of `lawnext.txt` (identical text in the IA and ACB copies).

- "privileg": exactly ONE hit, p1, in a description of e-discovery, not about AI input or privilege waiver:

> A well-known use is electronic discovery in litigation, in which lawyers use technology-assisted review to categorize vast quantities of documents as responsive or non-responsive and to segregate privileged documents. (src: aba512/lawnext.txt)

- "waive": NOT FOUND (searched the full 794-line text).
- "work product" and "work-product": NOT FOUND.
- "attorney-client": NOT FOUND.

Conclusion (pp14-15) lists the duties again (competence, confidentiality, communication, supervision, candor, fees). Chair: Bruce Green. Footer: "©2024 by the American Bar Association."

### 1.4 What the evidence sheet says (E1) and where it is wrong, incomplete or unsupported

Sheet text (packet.json, key `evidence_sheet`, sha256 of packet.json `4f7f71cc206087b9b346450240fb197deaf8d895822cecd978d92d20b2b43eff`):

"E1. American Bar Association, Formal Opinion 512, Generative Artificial Intelligence Tools (29 July 2024). Shows: ABA ethics guidance that ties lawyers' use of generative AI to existing duties, including competence and independent review of AI output. Does not show: binding state law in every jurisdiction, later amendments, or how often lawyers actually comply. Bears on the regulation rival: the professional rules may shape the outcome on their own."

Also on the sheet: "Privilege rulings on third-party AI: not established."

Check against the text:
- "ties lawyers' use ... to existing duties, including competence and independent review of AI output": supported (opening summary; Part II.A).
- "Does not show binding state law": correct. It is an ABA opinion on the Model Rules (fn. 4).
- The sheet omits the item most likely to matter for the corporate-legal question: the opinion states that informed consent is required before inputting client information into "many of today's self-learning GAI tools", and ties that conclusion to the state of the tools "as of the publication of this opinion" (fn. 34). It says consent cannot be boilerplate. It also says client disclosure under Rule 1.4 may be unnecessary depending on the facts. A persona that says "ABA 512 requires client consent for any AI use" would overstate it; one that says "512 requires nothing about disclosure" would understate it.
- The sheet omits the date of the Model Rules version (August 2023) and that the opinion expects further guidance.
- "Privilege rulings on third-party AI: not established": consistent. Opinion 512 does not discuss privilege waiver or work product (NOT FOUND above). Its only "privileged" is the e-discovery sentence.
- The sheet does not say what the opinion says about hallucination evidence. Its fn. 14 cites Magesh et al. (17%-33% for legal-research products), not Dahl et al. A memo that attributes the Dahl numbers to the ABA would be wrong.

### 1.5 Problems found

1. A claim that Opinion 512 addresses privilege, waiver or work product has no support in the text. The sheet's "not established" is the correct position.
2. Footnote 4 dates the Model Rules to August 2023. Rule changes after that date are not covered; "later amendments" is a real gap, but I did not check any later amendment.
3. Informed-consent language is conditional ("many of today's self-learning GAI tools"; fn. 34). The opinion itself says the conclusion may change as the technology develops.
4. The ABA live site returned 403 to automated fetches; the ABA site later showed an outage notice dated "December 4, 2026". Primary text rests on the Internet Archive capture of the ABA-hosted file, not on a live fetch of the ABA site.

### 1.6 Open items

- No live ABA fetch was possible. The archived ABA file is byte-identical to LawNext, so text risk is low.
- State bar opinions and any later ABA amendments or revised Model Rules were not checked.
- Sedona and Lexis files are not usable as text of the opinion.

---

## 2. ABA Model Rule 1.6, Confidentiality of Information

### 2.1 Identification

- Title: Rule 1.6: Confidentiality of Information (ABA Model Rules of Professional Conduct, "Client-Lawyer Relationship").
- Copies compared:
  1. ABA page, as archived by the Internet Archive (the user's `web.archive.org/web/2024/<ABA URL>` redirected to the capture of 2024-12-30 03:37:46): PRIMARY (archived). A later capture of 2026-11-18 has the same rule text.
  2. federalstatelaw.com/library/aba-model-rules/1.6: SECONDARY. A commercial aggregator ("trading name of Vincony AI Ltd"; "Sourced from the American Bar Association... for educational reference only"). Rule text only; no comments.
  3. Cornell LII: NOT AVAILABLE. The LII `ethics/aba/current/...` URL redirected to a Wex page, so LII does not host the ABA Model Rules.
- Primary copy: the ABA page. Does the text match? The rule text (a)-(c) of federalstatelaw equals the ABA 2024-12-30 capture after whitespace normalization (compared 1,913 characters, identical). The ABA 2026-11-18 capture equals the 2024-12-30 capture.

### 2.2 Access log

| URL | Status / tool | Retrieved | Bytes | sha256 | Local path |
|---|---|---|---|---|---|
| https://federalstatelaw.com/library/aba-model-rules/1.6 | 200, curl | 2026-12-10 | 78,058 | f82ec187ca3786eb89b2e215b9de6aee4bdd0856925a38f9706f1699fde5d07c | rule16/federalstatelaw.html (text: federalstatelaw.txt, 4,889 bytes) |
| web.archive.org/web/2024/<ABA rule 1.6 URL> (redirected to capture 2024-12-30 03:37:46) | 200, curl | 2026-12-10 | 121,170 | 7275bfb923989a266a1ddd2046f46a7202f1aa90d08e99209cea2da790167188 | rule16/aba_ia_2024.html |
| same capture, id_ (raw bytes) | 200, curl | 2026-12-10 | 115,539 | a0a7cf7adf58a47915fd1ec408a5b188e0321d00bc791a92f2d0bd7640fed7c0 | rule16/aba_ia_20241230_raw.html (text 3,717 bytes, sha256 ea1d9031e3a6d97c708d1c4e9c017d02dffe931e09cbb3e9899c8c3f68bb2848: aba_ia_20241230_raw.txt; the text of aba_ia_2024.html is identical) |
| Wayback capture 2026-11-18 of the rule page | 200, curl | 2026-12-10 | 129,015 | 797e002264f458974d3ffbdee1e5e1affc9a79ce155afb48a2ed4aaf9840b155 | rule16/aba_ia_20261118.html |
| Wayback capture 2024-12-30 03:37:54, ABA comment page, id_ | 200, curl | 2026-12-10 | 130,794 | 540299dfc0de4a53641238d140c185261e29a7013feecd8251553520b9918280 | rule16/aba_comment_ia_20241230_raw.html (text 19,075 bytes, sha256 6bc5cbdc6a8d31cbd57b8f12b194ba8b02b9bf1645241bfc874b97941518451f: aba_comment_ia_20241230_raw.txt) |
| comment page, non-id_ form of the same capture | 200, curl | 2026-12-10 | 136,458 | 35929283...04307d0c43 (prefix and suffix) | rule16/aba_comment_ia.html |
| later comment captures 2026-08-31 / 2026-11-11 | 200, curl | 2026-12-10 | 133,970 / 144,757 | ee2afa6f46e5696dbbfb26ccb423aedba59330f0dc136942d04e5f73cb6dfb50 / 47c0fc64c04a801caa38a61f50dbc7c373b446458ebdeec084c5735915153089 | rule16/aba_comment_ia_20260831130827.html / aba_comment_ia_20261111090217.html |
| comment capture 2026-12-06 (ABA outage notice only) | 200, curl | 2026-12-10 | 27,216 | 198bba650bf5b3a0a19a6772b77320c8665cf425d641d6af777bc25c71a29264 | rule16/aba_comment_ia_20261206.html |
| ABA rule page direct | 403 Cloudflare, curl | 2026-12-10 | 5,538 | bb778d9551206a237c5054dad3620dcbbfff47d3969e03878d7821d632c80a09 | rule16/aba_direct.html |
| LII ethics/aba URL | 200 (redirect to a Wex page), curl | 2026-12-10 | 29,210 | f819a49483a3105d245869ee8b115f09af4320145323291ed392868cdd17fe4e | rule16/lii_ethics.html |
| Wayback CDX listing | 200, curl | 2026-12-10 | 14,472 | e237bbb057d6cfc6de2860f5df742143045c079f149e41dc5b63f72dda58e119 | rule16/cdx.txt |

Comparisons made. Comment pages: the 2026-08-31 and 2026-11-11 captures differ from the 2024-12-30 capture by one inserted sentence in Comment [10] (public criticism, such as a negative online review, "is not in itself a 'controversy between that lawyer and the client'"). That sentence is absent from captures of 2024-12-30, 2025-09-18, 2025-10-07, 2025-12-05 and 2026-01-15. Comments [18] and [19] are unchanged across captures. So the rule has been amended in comment text in 2026; paragraphs (a)-(c) did not change in the captures I compared.

### 2.3 Quote bank (ABA page as archived 2024-12-30; page title "Rule 1.6: Confidentiality of Information")

Rule 1.6(a)

> A lawyer shall not reveal information relating to the representation of a client unless the client gives informed consent, the disclosure is impliedly authorized in order to carry out the representation or the disclosure is permitted by paragraph (b). (src: rule16/aba_ia_20241230_raw.txt)

Rule 1.6(c)

> A lawyer shall make reasonable efforts to prevent the inadvertent or unauthorized disclosure of, or unauthorized access to, information relating to the representation of a client. (src: rule16/aba_ia_20241230_raw.txt)

Rule 1.6(b)(7), closing words (privilege appears here)

> but only if the revealed information would not compromise the attorney-client privilege or otherwise prejudice the client. (src: rule16/aba_ia_20241230_raw.txt)

Comment [3] (privilege and work product named as related bodies of law)

> The principle of client-lawyer confidentiality is given effect by related bodies of law: the attorney-client privilege, the work product doctrine and the rule of confidentiality established in professional ethics. The attorney-client privilege and work product doctrine apply in judicial and other proceedings in which a lawyer may be called as a witness or otherwise required to produce evidence concerning a client. (src: rule16/aba_comment_ia_20241230_raw.txt)

Comment [18], "Acting Competently to Preserve Confidentiality"

> Paragraph (c) requires a lawyer to act competently to safeguard information relating to the representation of a client against unauthorized access by third parties and against inadvertent or unauthorized disclosure by the lawyer or other persons who are participating in the representation of the client or who are subject to the lawyer's supervision. See Rules 1.1, 5.1 and 5.3. The unauthorized access to, or the inadvertent or unauthorized disclosure of, information relating to the representation of a client does not constitute a violation of paragraph (c) if the lawyer has made reasonable efforts to prevent the access or disclosure. Factors to be considered in determining the reasonableness of the lawyer's efforts include, but are not limited to, the sensitivity of the information, the likelihood of disclosure if additional safeguards are not employed, the cost of employing additional safeguards, the difficulty of implementing the safeguards, and the extent to which the safeguards adversely affect the lawyer's ability to represent clients (e.g., by making a device or important piece of software excessively difficult to use). A client may require the lawyer to implement special security measures not required by this Rule or may give informed consent to forgo security measures that would otherwise be required by this Rule. Whether a lawyer may be required to take additional steps to safeguard a client's information in order to comply with other law, such as state and federal laws that govern data privacy or that impose notification requirements upon the loss of, or unauthorized access to, electronic information, is beyond the scope of these Rules. For a lawyer's duties when sharing information with nonlawyers outside the lawyer's own firm, see Rule 5.3, Comments [3]-[4]. (src: rule16/aba_comment_ia_20241230_raw.txt)

Comment [19]

> When transmitting a communication that includes information relating to the representation of a client, the lawyer must take reasonable precautions to prevent the information from coming into the hands of unintended recipients. This duty, however, does not require that the lawyer use special security measures if the method of communication affords a reasonable expectation of privacy. Special circumstances, however, may warrant special precautions. Factors to be considered in determining the reasonableness of the lawyer's expectation of confidentiality include the sensitivity of the information and the extent to which the privacy of the communication is protected by law or by a confidentiality agreement. A client may require the lawyer to implement special security measures not required by this Rule or may give informed consent to the use of a means of communication that would otherwise be prohibited by this Rule. Whether a lawyer may be required to take additional steps in order to comply with other law, such as state and federal laws that govern data privacy, is beyond the scope of these Rules. (src: rule16/aba_comment_ia_20241230_raw.txt)

Copy comparison for the same rule text (federalstatelaw, SECONDARY copy):

> A lawyer shall make reasonable efforts to prevent the inadvertent or unauthorized disclosure of, or unauthorized access to, information relating to the representation of a client. (src: rule16/federalstatelaw.txt)

### 2.4 What the evidence sheet says

Rule 1.6 is not an item on the sheet (E1 and E2 above are the S1 items on it). The sheet's "Privilege rulings on third-party AI: not established" bears on it indirectly: Rule 1.6 and its comments name the attorney-client privilege and work product doctrine as separate bodies of law (Comment [3]) and tie the reasonable-efforts duty to the lawyer's own conduct, not to any holding that sending data to an AI vendor does or does not waive privilege.

### 2.5 Problems found

1. A claim that Rule 1.6 or its comments address generative AI would be wrong: the comments I read contain no mention of AI. NOT FOUND for "artificial", "AI", "generative" in the comment text I extracted (I did not run a separate search on that exact word list; I read Comments [18] and [19] in full above). Treat this as "not seen" rather than a confirmed absence for the whole comment page.
2. Comment [18] says unauthorized access does not violate (c) "if the lawyer has made reasonable efforts"; it is a conduct standard, not a guarantee of confidentiality or of privilege.
3. The ABA comment text was amended in 2026 (Comment [10]); a citation should give the capture date.
4. federalstatelaw is a commercial aggregator with an educational-use notice; do not cite it as the ABA's text. The comparison shows the rule text matches.

### 2.6 Open items

- State-adopted versions of Rule 1.6 (differ by jurisdiction) were not checked.
- The live ABA page was not fetched (403). The archived ABA page is the primary copy.
- The word-level AI search of the comment page was not run as a separate step (see 2.5, item 1).

---

## 3. Federal Rule of Civil Procedure 26 (LII)

### 3.1 Identification

- Title: Federal Rules of Civil Procedure, Rule 26, "Duty to Disclose; General Provisions Governing Discovery". Copy requested: https://www.law.cornell.edu/rules/frcp/rule_26 (LII, Cornell Law School).
- Official copy used for comparison: GPO House Judiciary Committee Print No. 4 (119th Congress), "DECEMBER 1, 2025", hosted at uscourts.gov, 142 pages. That is PRIMARY.
- Class: LII = FAITHFUL MIRROR of the GPO/uscourts pamphlet for 26(b)(3) and 26(b)(5), shown by comparison (below).
- Effective version. The LII amendment note ends "...Apr. 29, 2015, eff. Dec. 1, 2015; Apr. 23, 2025, eff Dec. 1, 2025)". uscourts.gov says "The Civil Rules were last amended in 2025." and "The Federal Rules of Civil Procedure were not amended in 2026". The current version shown is therefore the one effective December 1, 2025. LII's page shows no separate "current through" line other than the amendment history.

### 3.2 Access log

| URL | Status / tool | Retrieved | Bytes | sha256 | Local path |
|---|---|---|---|---|---|
| https://www.law.cornell.edu/rules/frcp/rule_26 | 200, curl | 2026-12-10 | 264,492 | 589a12e473a7b17945707c882551a9bf7ca65394d0b5f474cb11f2e6ec90e3bc | frcp26/lii_rule26.html |
| (text of the LII page, via a stdlib HTML-to-text helper outside SRC) | local script | 2026-12-10 | 224,377 | 96761c15a627e99c41ff2f67496cb7ec571f7de6a5340b160fb9998ec135f873 | frcp26/lii_rule26.txt |
| https://www.uscourts.gov/forms-rules/current-rules-practice-procedure/federal-rules-civil-procedure | 200, curl | 2026-12-10 | 226,028 | b4bed78181d9da4440d7fa0dfdac5067980cec102e0c4975a9b84d5e0186b5da | frcp26/uscourts_page.html (text: uscourts_page.txt, 17,802 bytes) |
| https://www.uscourts.gov/sites/default/files/document/federal-rules-of-civil-procedure.pdf | 200, curl | 2026-12-10 | 415,707 | bd8705fc038d87e4fe222a7ea2e4324222c9430e2373fce56826bd2dfa2f8baf | frcp26/uscourts_frcp.pdf (text via `pdftotext -layout`: uscourts_frcp.txt, 428,161 bytes) |

Comparison. After joining hyphenated line-breaks, stripping page headers and ignoring case, the text of 26(b)(3) (1,491 characters) and of 26(b)(5) (1,277 characters) is identical between LII and the GPO pamphlet.

### 3.3 Quote bank

uscourts.gov currency statement

> The Civil Rules were last amended in 2025. (src: frcp26/uscourts_page.txt)

> The Federal Rules of Civil Procedure were not amended in 2026, however, each year an updated PDF pamphlet of rules is produced. (src: frcp26/uscourts_page.txt)

> Federal Rules of Civil Procedure Pamphlet, Dec. 1, 2025 (src: frcp26/uscourts_page.txt)

Rule 26(b)(3)(A), Documents and Tangible Things

> Documents and Tangible Things. Ordinarily, a party may not discover documents and tangible things that are prepared in anticipation of litigation or for trial by or for another party or its representative (including the other party's attorney, consultant, surety, indemnitor, insurer, or agent). But, subject to Rule 26(b)(4), those materials may be discovered if: (i) they are otherwise discoverable under Rule 26(b)(1); and (ii) the party shows that it has substantial need for the materials to prepare its case and cannot, without undue hardship, obtain their substantial equivalent by other means. (src: frcp26/lii_rule26.txt)

Rule 26(b)(3)(B), Protection Against Disclosure

> Protection Against Disclosure. If the court orders discovery of those materials, it must protect against disclosure of the mental impressions, conclusions, opinions, or legal theories of a party's attorney or other representative concerning the litigation. (src: frcp26/lii_rule26.txt)

Rule 26(b)(3)(C), Previous Statement

> Previous Statement. Any party or other person may, on request and without the required showing, obtain the person's own previous statement about the action or its subject matter (src: frcp26/lii_rule26.txt)

Rule 26(b)(5)(A), Information Withheld

> Claiming Privilege or Protecting Trial-Preparation Materials. (A) Information Withheld. When a party withholds information otherwise discoverable by claiming that the information is privileged or subject to protection as trial-preparation material, the party must: (i) expressly make the claim; and (ii) describe the nature of the documents, communications, or tangible things not produced or disclosed—and do so in a manner that, without revealing information itself privileged or protected, will enable other parties to assess the claim. (src: frcp26/lii_rule26.txt)

Rule 26(b)(5)(B), Information Produced (the clawback procedure)

> (B) Information Produced. If information produced in discovery is subject to a claim of privilege or of protection as trial-preparation material, the party making the claim may notify any party that received the information of the claim and the basis for it. After being notified, a party must promptly return, sequester, or destroy the specified information and any copies it has; must not use or disclose the information until the claim is resolved; must take reasonable steps to retrieve the information if the party disclosed it before being notified; and may promptly present the information to the court under seal for a determination of the claim. The producing party must preserve the information until the claim is resolved. (src: frcp26/lii_rule26.txt)

Rule 26(f)(3)(D) (the only place Rule 26 text mentions Federal Rule of Evidence 502)

> any issues about claims of privilege or of protection as trial-preparation materials, including the timing and method for complying with Rule 26(b)(5)(A) and—if the parties agree on a procedure to assert these claims after production—whether to ask the court to include their agreement in an order under Federal Rule of Evidence 502; (src: frcp26/lii_rule26.txt)

2006 Committee Note (LII Committee Notes section)

> Rule 26(b)(5)(B) does not address whether the privilege or protection that is asserted after production was waived by the production. The courts have developed principles to determine whether, and under what circumstances, waiver results from inadvertent production of privileged or protected information. (src: frcp26/lii_rule26.txt)

> Rule 26(b)(5)(B) is added to establish a parallel procedure to assert privilege or protection as trial-preparation material after production, leaving the question of waiver to later determination by the court. (src: frcp26/lii_rule26.txt)

### 3.4 What the evidence sheet says

FRCP 26 is not an item on the sheet. The sheet's line "Privilege rulings on third-party AI: not established" is consistent with Rule 26: the rule text contains no reference to AI or to third-party tools.

### 3.5 Problems found

1. Rule 26(b)(3) protects "documents and tangible things" prepared "in anticipation of litigation or for trial"; it is a discovery rule, not a ruling on whether feeding material into an AI tool affects protection. Nothing in the text says so.
2. Rule 26(b)(5)(B) sets a notice-and-return procedure and, per the 2006 Committee Note, "does not address" waiver. Any claim that Rule 26 "protects against waiver" is unsupported by the rule text; waiver is left to courts and to FRE 502, which I did not read.
3. The Committee Notes sections on the LII page are numerous (2006, 2025 among them). I quoted only the 2006 note. I did not read the 2025 amendment note for this assignment beyond locating it (LII line ~501), so I cannot say what the 2025 amendment changed in Rule 26.

### 3.6 Open items

- FRE 502 not read.
- 2025 Committee Note content not read.
- State procedural rules not checked.

---

## 4. Dahl, Magesh, Suzgun and Ho, "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models"

### 4.1 Identification

- Authors: Matthew Dahl (Yale), Varun Magesh, Mirac Suzgun, Daniel E. Ho (Stanford).
- Journal of Legal Analysis, Volume 16, Issue 1, 2024, Pages 64-93. DOI 10.1093/jla/laae003. Published online 26 June 2024 (Crossref). CC BY-NC 4.0 (version of record per Crossref).
- arXiv 2401.01301. Journal reference on arXiv abs page: "Journal of Legal Analysis 16, no. 1 (2024): 64-93". v1 submitted Tue 2 Jan 2024 17:28:06 UTC; v2 Fri 21 Jun 2024 15:32:27 UTC.
- Copies:
  - Journal version of record (full text), reached through an Internet Archive capture of the OUP page of 2026-11-21: PRIMARY (archived). The live OUP page and doi.org returned 403.
  - arXiv v1 and v2 PDFs: SECONDARY (author preprints; text differs from the journal in places, and v1 differs from v2).
  - Crossref metadata JSON: SECONDARY for metadata (volume, issue, pages).
- Important: three abstracts exist. They differ, and the 58% and 88% figures appear in different places in different versions.

### 4.2 Access log

| URL | Status / tool | Retrieved | Bytes | sha256 | Local path |
|---|---|---|---|---|---|
| https://arxiv.org/abs/2401.01301 (shows v2) | 200, curl | 2026-12-10 | 43,631 | 8e61acced370ed804809a6e693c283d15c3df9fe5d896718bc86c95a8d635c0d | dahl/arxiv_abs.html (text: arxiv_abs.txt, 5,211 bytes) |
| https://arxiv.org/abs/2401.01301v1 | 200, curl | 2026-12-10 | 41,824 | 20bbb0996868b0b9e401ee51f5c928646d355ba7f3a73c69b31f0dcbc2954330 | dahl/arxiv_abs_v1.html (text: arxiv_abs_v1.txt, 4,992 bytes) |
| https://arxiv.org/pdf/2401.01301v1 | 200, curl | 2026-12-10 | 2,301,815 | 004d505710f71ddf8f0a46b4b86cfe8c337d07aecc05d088e19b51c38c95a55d | dahl/arxiv_v1.pdf (37 pages; text: arxiv_v1_raw.txt in reading order, 111,274 bytes, use this; arxiv_v1.txt layout mode, 165,058 bytes, interleaved columns, not used for quotes) |
| https://arxiv.org/pdf/2401.01301v2 | 200, curl | 2026-12-10 | 2,577,422 | 4cf7f8eacf806b72ce83ba1d34b57f618613cd976183e1f52a08738f2f1b8767 | dahl/arxiv_v2.pdf (80 pages; text: arxiv_v2.txt, 176,817 bytes) |
| https://api.crossref.org/works/10.1093/jla/laae003 | 200, curl | 2026-12-10 | 27,224 | 254a11da6f1eab94ed69190c6ea2ca8e4b1d78b8ac3ea8e5e711b415721055b3 | dahl/crossref.json |
| http://web.archive.org/web/20261121180024id_/https://academic.oup.com/jla/article/16/1/64/7699227 | 200, curl | 2026-12-10 | 552,961 | 77d62dadbfb17a3533cdaf3b019ba824a359e7b170bbeed65572c89915061abe | dahl/oup_ia.html (text: oup_ia.txt, 120,436 bytes, sha256 9b0c46757715eaff02319bb30fe440cbaec93e2fd250e87effcede6c69540569) |
| https://doi.org/10.1093/jla/laae003 | 403 Cloudflare, curl | 2026-12-10 | 5,129 | e82fe536a8cc333b5877b417ab8161db0531f3f876a08b3fc9f58e4e0f1a5e10 | dahl/doi.html |
| https://academic.oup.com/jla/article/16/1/64/7699227 | 403 Cloudflare, curl | 2026-12-10 | 5,131 | fa8105e1a4e6ca109201f6ff475b17e3de667ffb91e37530723342e59f5efb44 | dahl/oup_article.html |

Version notes. arXiv v2 PDF: cover "arXiv:2401.01301v2 [cs.CL] 21 Jun 2024", "April 25, 2024", "Journal of Legal Analysis (forthcoming)". Journal HTML has no per-section page numbers. A sentence-level test of journal text against arXiv v2 matched 264 of 332 sentences verbatim after normalization; the remainder were layout, figure and list-marker differences. This is not a full line-by-line diff, so I cannot say the two are textually identical. The journal's figure numbering: Fig. 1 complexity, Fig. 2 hierarchy, Fig. 3 USCOA jurisdiction, Fig. 4 prominence, Fig. 5 year, Fig. 6 by-LLM.

### 4.3 Abstracts, each labeled by version

arXiv v1 abstract (abs page v1)

> Large language models (LLMs) have the potential to transform the practice of law, but this potential is threatened by the presence of legal hallucinations -- responses from these models that are not consistent with legal facts. We investigate the extent of these hallucinations using an original suite of legal queries, comparing LLMs' responses to structured legal metadata and examining their consistency. Our work makes four key contributions: (1) We develop a typology of legal hallucinations, providing a conceptual framework for future research in this area. (2) We find that legal hallucinations are alarmingly prevalent, occurring between 69% of the time with ChatGPT 3.5 and 88% with Llama 2, when these models are asked specific, verifiable questions about random federal court cases. (3) We illustrate that LLMs often fail to correct a user's incorrect legal assumptions in a contra-factual question setup. (4) We provide evidence that LLMs cannot always predict, or do not always know, when they are producing legal hallucinations. Taken together, these findings caution against the rapid and unsupervised integration of popular LLMs into legal tasks. Even experienced lawyers must remain wary of legal hallucinations, and the risks are highest for those who stand to benefit from LLMs the most -- pro se litigants or those without access to traditional legal resources. (src: dahl/arxiv_abs_v1.txt)

arXiv v2 abstract (abs page as of the v2 listing; this is where "58% ... 88%" appears in an abstract)

> Do large language models (LLMs) know the law? These models are increasingly being used to augment legal practice, education, and research, yet their revolutionary potential is threatened by the presence of hallucinations -- textual output that is not consistent with legal facts. We present the first systematic evidence of these hallucinations, documenting LLMs' varying performance across jurisdictions, courts, time periods, and cases. Our work makes four key contributions. First, we develop a typology of legal hallucinations, providing a conceptual framework for future research in this area. Second, we find that legal hallucinations are alarmingly prevalent, occurring between 58% of the time with ChatGPT 4 and 88% with Llama 2, when these models are asked specific, verifiable questions about random federal court cases. Third, we illustrate that LLMs often fail to correct a user's incorrect legal assumptions in a contra-factual question setup. Fourth, we provide evidence that LLMs cannot always predict, or do not always know, when they are producing legal hallucinations. Taken together, our findings caution against the rapid and unsupervised integration of popular LLMs into legal tasks. Even experienced lawyers must remain wary of legal hallucinations, and the risks are highest for those who stand to benefit from LLMs the most -- pro se litigants or those without access to traditional legal resources. (src: dahl/arxiv_abs.txt)

Journal version of record abstract (oup_ia.txt line 149; the arXiv v2 PDF p2 and Crossref carry the same shorter text; the 88% figure is NOT in it)

> Do large language models (LLMs) know the law? LLMs are increasingly being used to augment legal practice, education, and research, yet their revolutionary potential is threatened by the presence of "hallucinations"—textual output that is not consistent with legal facts. We present the first systematic evidence of these hallucinations in public-facing LLMs, documenting trends across jurisdictions, courts, time periods, and cases. Using OpenAI's ChatGPT 4 and other public models, we show that LLMs hallucinate at least 58% of the time, struggle to predict their own hallucinations, and often uncritically accept users' incorrect legal assumptions. We conclude by cautioning against the rapid and unsupervised integration of popular LLMs into legal tasks, and we develop a typology of legal hallucinations to guide future research in this area. (src: dahl/oup_ia.txt)

Bottom line on the figures. The "58%" is the ChatGPT 4 rate and the "88%" is the Llama 2 rate, both for "a direct, verifiable question about a randomly selected federal court case". v1 gave 69% (ChatGPT 3.5) as the low end because GPT 4 was not in v1. The journal abstract says only "at least 58%". The journal's Section 1 states the 58%-88% range:

> In Section 5, we present our results. Our findings reveal the widespread occurrence of legal hallucinations: when asked a direct, verifiable question about a randomly selected federal court case, LLMs hallucinate between 58% (ChatGPT 4) and 88% (Llama 2) of the time. However, we also find that LLMs perform better on cases that are newer, more salient, and from more prominent legal jurisdictions, suggesting that the risks of legal monoculture are real. (src: dahl/oup_ia.txt)

v1 intro for comparison (arxiv_v1_raw.txt, 69% and 88%):

> LLMs hallucinate between 69% (ChatGPT 3.5) and 88% (Llama 2) of the time (Figure 1). (src: dahl/arxiv_v1_raw.txt)

### 4.4 Method: which models, which test (journal version unless stated)

> We draw 5,000 cases from each level of the judiciary (src: dahl/oup_ia.txt)

(Levels are Supreme Court of the United States (SCOTUS), U.S. Courts of Appeals (USCOA) and U.S. District Courts (USDC); federal cases only.)

> OpenAI's ChatGPT 4 (gpt-4-1106-preview (src: dahl/oup_ia.txt)

> OpenAI's ChatGPT 3.5 (gpt-3.5-turbo-0613 (src: dahl/oup_ia.txt)

> Google's PaLM 2 (text-bison-001 (src: dahl/oup_ia.txt)

> Meta's Llama 2 (Llama-2-13b-chat-hf (src: dahl/oup_ia.txt)

> We run each query under both "zero-shot" and "three-shot" prompting setups. (src: dahl/oup_ia.txt)

> In total, we execute more than 800,000 queries (src: dahl/oup_ia.txt)

Reference-free tasks give only a lower bound:

> it only allows us to establish a lower bound on the hallucination rate for our reference-free queries (src: dahl/oup_ia.txt)

Abstentions: counted as non-hallucinations in v2/journal; dropped in v1.

> In these instances, we nevertheless count the response as a non-hallucination, on the theory that an LLM cannot hallucinate when it is affirmatively abstaining from responding (src: dahl/oup_ia.txt)

> Throughout, we also drop from our analyses any instances of LLMs refusing to respond to our queries. (src: dahl/arxiv_v1_raw.txt)

From my earlier reading of the arXiv v2 PDF (page numbers are the v2 PDF's printed pages): Table 2 (p13) lists 14 tasks in three complexity tiers (low: Existence, Court, Citation, Author; moderate: Disposition, Quotation, Authority, Overruling year; high: Doctrinal agreement, Factual background, Procedural posture, Subsequent history, Core legal question, Central holding); main experiments run at temperature 0 (p8). I did not re-verify these two items by quote in this pass, so they carry the label "read from the v2 PDF, not re-quoted here".

### 4.5 Variation by task, court level, jurisdiction, prominence, year, model (journal version)

Task complexity (Section 5.1.1)

> in part driven by their tendency to always answer "yes" when asked about the existence of any case (src: dahl/oup_ia.txt)

> near 0.5—represent little improvement over random guessing, and are actually sometimes worse. (src: dahl/oup_ia.txt)

> even on the easier reference-free tasks—Factual background and Procedural posture—our LLMs hallucinate at least 49% of the time. Performance degrades fur- ther on the most complex Core legal question and Central holding tasks, with hallucinations arising in response to at least 59% and 63% of our queries, respectively. (src: dahl/oup_ia.txt)

(The text "fur- ther" is a hyphenation artifact of the HTML extraction; the word is "further". The v1 text reads "at least 57%" for Procedural posture and "at least 75%" for Core legal question and Central holding, so those figures changed between v1 and the journal.)

Court level (5.1.2)

> We find that across all tasks and all LLMs, hallucinations are lowest in the highest levels of the judiciary, and vice-versa (Figure 2). Thus, our LLMs perform best on tasks at the SCOTUS level, worse on tasks at the USCOA level, and worst on tasks at the USDC level. (src: dahl/oup_ia.txt)

Jurisdiction (5.1.3; figure 3 is for post-1981 cases only)

> By contrast, performance tends to be worst in the circuits in the geographic center of the country. (src: dahl/oup_ia.txt)

Prominence (5.1.4)

> We find that case prominence is negatively correlated with hallucination, reaffirming our results from above (Figure 4). However, we also note that a sharp slope change occurs around the 90th prominence percentile in the GPT 4, GPT 3.5, and PaLM 2 models. (src: dahl/oup_ia.txt)

Year (5.1.5)

> hallucinations are most common among the Supreme Court's oldest and newest cases, and least common among its post-war Warren Court cases (1953–1969). (src: dahl/oup_ia.txt)

By model (5.1.6, Figure 6 caption)

> GPT 4 performs best overall, followed by GPT 3.5, followed by PaLM 2, followed by Llama 2 (Figure 6). (src: dahl/oup_ia.txt)

> Hallucination rates by LLM, all reference-based tasks pooled. Hallucinations are common across all LLMs when they are asked a direct, verifiable question about a federal court case, but GPT 4 performs best overall. (src: dahl/oup_ia.txt)

Bar values in Figures 1 and 6 (0.58, 0.69, 0.72, 0.88) were read from figure labels in the PDF, with the bar-to-model mapping inferred (v1 Fig. 1 shows 0.69, 0.72, 0.88 for GPT 3.5, PaLM 2, Llama 2): read from image, not text-verified.

Calibration (journal calibration discussion; pooled expected calibration error)

> our LLMs systematically overestimate their confidence relative to their actual rate of hallucination (src: dahl/oup_ia.txt)

(Pooled ECE: PaLM 2 0.057, GPT 3.5 0.099, GPT 4 0.190, Llama 2 0.421, as stated in the journal text around its lines 638-640; I verified the sentence above by quote and the ECE numbers by reading but not by the script.)

Contra-factual premises (5.2)

> Llama 2 often states that the case or justice does not exist at all. (src: dahl/oup_ia.txt)

(Fig. 8 pooled contra-factual rates in the arXiv v2 PDF: 0.69 GPT 4, 0.52 GPT 3.5, 0.99 PaLM 2, 0.02 Llama 2, read from the figure: read from image, not text-verified.)

Discussion (journal)

> In short, we find that the risks are highest for those who would benefit from LLMs most—under-resourced or pro se litigants. (src: dahl/oup_ia.txt)

> These methods have shown promising results in significantly reducing hallucinated content and enhancing the accuracy, reliability, and faithfulness of model outputs. However, we caution that these approaches are not without limitations. (src: dahl/oup_ia.txt)

Scope note from my reading: the study tests general-purpose, off-the-shelf LLMs queried closed-book about federal case law. It does not test retrieval-augmented legal research products, state law, or corporate legal work.

### 4.6 What the evidence sheet says (E2) and where it is wrong, incomplete or unsupported

Sheet text:

"E2. Dahl, Magesh, Suzgun and Ho, 'Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models', Journal of Legal Analysis 16(1), 2024. Shows: tested public models produced legal hallucinations on U.S. case-law questions, so verification needs depend on task and jurisdiction. Does not show: how 2026 legal products perform, effects inside corporate legal work, or future error rates. Bears on the capability rival."

- Citation: correct except "Journal of Legal Analysis" (the sheet's first line gives "Journal of Legal Analysis 16(1), 2024", fine). The sheet gives no page range; it is 64-93.
- "tested public models produced legal hallucinations on U.S. case-law questions": supported. The study is about federal case law only.
- "so verification needs depend on task and jurisdiction": partly supported. The journal text shows variation by task complexity, court level, circuit, prominence and year. The step to "verification needs" is an inference by the sheet, not a finding of the paper.
- Incomplete: omits the vintage (four 2023-era models: gpt-4-1106-preview, gpt-3.5-turbo-0613, text-bison-001, Llama-2-13b-chat-hf), the closed-book design, and that the headline figures are pooled over reference-based tasks. Omits that some tasks sit near coin-flip (doctrinal agreement near 0.5) and that the worst hallucination is at the lower courts.
- Does not give any rate. If a memo supplies "58%" or "88%", the figure must be tied to model and version: 58% is ChatGPT 4 and 88% is Llama 2 in the journal Section 1 and the arXiv v2 abstract; the journal abstract itself says only "at least 58%"; v1 gave 69% (ChatGPT 3.5) as the low end.
- "Does not show how 2026 legal products perform": correct. The study predates retrieval-based legal products (the Magesh et al. product study, which ABA 512 fn. 14 cites, is a separate paper).

### 4.7 Problems found

1. The 58%-88% range and the models it refers to differ between arXiv v1 (69%-88%), the arXiv v2 abstract (58%-88%), and the journal abstract ("at least 58%"). A memo must say which.
2. Rates are pooled averages across reference-based tasks; tasks and courts vary widely. A single "LLMs hallucinate X% of the time" is a simplification the paper itself qualifies.
3. v2 and the journal count abstentions as non-hallucinations; v1 dropped them, so pooled rates are not strictly comparable across versions.
4. Reference-free task rates are lower bounds by the authors' design.
5. The journal HTML has no per-section page numbers; I cite sections and the 64-93 range.
6. The arXiv and journal texts differ in places (for example, "at least 57%" in v1 against 49% and 59% and 63% in the journal for different tasks); treat the journal as the version of record only for passages quoted from the journal text above.

### 4.8 Open items

- OUP PDF, SSRN version and the Online Appendix were not read. The journal text refers to the Online Appendix for abstention frequencies and fake-case existence tests.
- Journal-versus-v2 comparison was a sentence-level test, not a full diff.
- Figure values (0.58, 0.69, 0.72, 0.88; contra-factual 0.69, 0.52, 0.99, 0.02) were read from figure labels in the PDF and are not text-verified.

---

## 5. Luccioni, Jernite and Strubell, "Power Hungry Processing: Watts Driving the Cost of AI Deployment?" (ACM FAccT 2024)

### 5.1 Identification

- Authors: Alexandra Sasha Luccioni, Yacine Jernite (Hugging Face), Emma Strubell (Carnegie Mellon University, Allen Institute for AI).
- Venue and year: ACM Conference on Fairness, Accountability, and Transparency (ACM FAccT '24), June 3-6, 2024, Rio de Janeiro, Brazil. Crossref: proceedings-article, published 2024-06-03, pages 85-99, publisher ACM, CC BY-SA 4.0. DOI 10.1145/3630106.3658542. arXiv 2311.16863.
- arXiv versions: v1 28 Nov 2023; v2 23 May 2024; v3 15 Oct 2024. The v3 PDF cites "ACM Reference Format ... ACM, New York, NY, USA, 21 pages." The v2 and v3 PDFs are in ACM format.
- Class: the ACM published version was NOT reached (403). arXiv v1/v2/v3: SECONDARY (author-posted preprints of the same paper). Crossref JSON: SECONDARY for metadata. All quotes below are from arXiv v3 unless labeled.
- Not an item on the evidence sheet.

### 5.2 Access log

| URL | Status / tool | Retrieved | Bytes | sha256 | Local path |
|---|---|---|---|---|---|
| https://arxiv.org/abs/2311.16863 (shows v3) | 200, curl | 2026-12-10 | 43,934 | 9b8aa3a9d2540e47f1d63f4f269175f837536405fdbdf6c005806664274d55c1 | luccioni/arxiv_abs.html (text 5,231 bytes) |
| https://arxiv.org/abs/2311.16863v1 | 200, curl | 2026-12-10 | 42,155 | 41176460fbddb6ae60d75de18a68568ffd3d8552a35812069dc370ffeb1ec1db | luccioni/arxiv_v1_abs.html (text 4,979 bytes) |
| https://arxiv.org/abs/2311.16863v3 | 200, curl | 2026-12-10 | 43,948 | c2ccef436f8660b094b76abb526d127ec7aeb115fecc6d1ccaf9857cbef705a8 | luccioni/arxiv_v3_abs.html (text 5,235 bytes) |
| https://arxiv.org/pdf/2311.16863 (v3, 21 pages) | 200, curl | 2026-12-10 | 936,671 | 997025051680fd262e80da571ddb74d2af4e8f023baea9b6d4bd7539d163ab33 | luccioni/arxiv_latest.pdf (text: arxiv_latest.txt, 85,279 bytes, sha256 d7d32308fae1081e2e1e7a3ad5ff0d9eaae7e93185decb6c8d5d34e4a857775e) |
| https://arxiv.org/pdf/2311.16863v1 (20 pages) | 200, curl | 2026-12-10 | 935,966 | 28a44f4a2976d796134c773aa0958bc7a6874864748eb3caac14ac6cd8957a62 | luccioni/arxiv_v1.pdf (text: arxiv_v1.txt, 80,514 bytes) |
| https://arxiv.org/pdf/2311.16863v2 (15 pages) | 200, curl | 2026-12-10 | 927,887 | 4538a0d7aa05dd58181cb6c10e65950caac141cfd0e1b06cbae5160218e8490f | luccioni/arxiv_v2.pdf (text: arxiv_v2.txt, 98,711 bytes) |
| https://api.crossref.org/works/10.1145/3630106.3658542 | 200, curl | 2026-12-10 | 19,854 | 2ea7a613dde9c45042dfa0109cb03dd5f58a6ba948c68c47cea511ab08ca810d | luccioni/crossref.json |
| https://doi.org/10.1145/3630106.3658542 | 403 Cloudflare, curl | 2026-12-10 | 5,132 | 5ebcfef4b5ace9b1ea33b90643caca91550d04cfabfbe6e8caf0120f54c279ac | luccioni/doi.html |
| ACM DOI landing (dl.acm.org) | 403 Cloudflare, curl | 2026-12-10 | 5,132 | 6b970c7e1474003de6142f441c059ff81889b13fcc16bc8a3b8c9d2bcb65c558 | luccioni/acm_doi.html |
| ACM PDF URL | 403 Cloudflare, curl | 2026-12-10 | 5,152 | 9517ab944e9b10d72c877dfa42ff4f1d29a9662ee9ca5140db5d9d4bf275130c | luccioni/acm_pdf_403.html |

Version comparison. The v1 and v3 abs-page abstracts are identical in text (only quote-mark typography differs). Table 2 (energy per 1,000 queries by task) is identical in v1, v2 and v3. One content difference found: the smartphone-charge comparison (v1 uses 0.012 kWh, "16% of a full smartphone charge", "950 smartphone charges"; v2 and v3 use 0.022 kWh, 9%, 522).

### 5.3 Quote bank (arXiv v3 PDF, printed pages)

Abstract (p1)

> Recent years have seen a surge in the popularity of commercial AI products based on generative, multi-purpose AI systems promising a unified approach to building machine learning (ML) models into technology. However, this ambition of “generality” comes at a steep cost to the environment, given the amount of energy these systems require and the amount of carbon that they emit. In this work, we propose the first systematic comparison of the ongoing inference cost of various categories of ML systems, covering both task-specific (i.e. finetuned models that carry out a single task) and ‘general-purpose’ models, (i.e. those trained for multiple tasks). We measure deployment cost as the amount of energy and carbon required to perform 1,000 inferences on representative benchmark dataset using these models. We find that multi-purpose, generative architectures are orders of magnitude more expensive than task-specific systems for a variety of tasks, even when controlling for the number of model parameters. We conclude with a discussion around the current trend of deploying multi-purpose generative ML systems, and caution that their utility should be more intentionally weighed against increased costs in terms of energy and emissions. All the data from our study can be accessed via an interactive demo to carry out further exploration and analysis. (src: luccioni/arxiv_latest.txt)

Scope and counts (introduction, p2; Section 3, pp3-5)

> we perform an extensive study measuring the amount of energy required to deploy various ML models and architectures, including large language models (LLMs) (src: luccioni/arxiv_latest.txt)

> We study 88 models across 10 tasks and 30 datasets, spanning applications in natural language and computer vision (src: luccioni/arxiv_latest.txt)

> we sampled 88 models (src: luccioni/arxiv_latest.txt)

> we selected the 8 most popular models from the HuggingFace Hub (by number of downloads) (src: luccioni/arxiv_latest.txt)

> We ran each set of inferences 10 times (src: luccioni/arxiv_latest.txt)

> without batching (src: luccioni/arxiv_latest.txt)

Hardware and measurement (p5)

> We ran all of our experiments on a node of 8 NVIDIA A100-SXM4-80GB GPUs hosted on Amazon Web Services, and used the Code Carbon package (src: luccioni/arxiv_latest.txt)

> While all of our experiments were run on a single GPU, the idle power usage of the other GPUs is also reflected in the numbers that we report in our results. (src: luccioni/arxiv_latest.txt)

> an average carbon intensity of 297.6 grams of CO2eq per kWh (src: luccioni/arxiv_latest.txt)

> we used a total of 754.66 kWh of energy and emitted 178.97 kg of CO2eq. (src: luccioni/arxiv_latest.txt)

Table 2 (p6), "Mean and standard deviation of energy per 1,000 queries for the ten tasks examined in our analysis", inference energy in kWh (mean / std). The table is quoted from the text extraction, where each row is a task name followed by two numbers; the rows are:

- text classification 0.002 / 0.001
- extractive question answering 0.003 / 0.001
- masked language modeling 0.003 / 0.001
- token classification 0.004 / 0.002
- image classification 0.007 / 0.001
- object detection 0.038 / 0.02
- text generation 0.047 / 0.03
- summarization 0.049 / 0.01
- image captioning 0.063 / 0.02
- image generation 2.907 / 3.31

> Mean and standard deviation of energy per 1,000 queries for the ten tasks examined in our analysis (src: luccioni/arxiv_latest.txt)

Text on task types (pp5-6)

> generative tasks such as text generation and summarization use, on average, over 10 times more energy for the same number of inferences (around 0.05 kWh for 1,000 inferences) (src: luccioni/arxiv_latest.txt)

> multimodal tasks such as image captioning and image generation are on the highest end of the spectrum (0.06-2.9 kWh for 1,000 inferences) (src: luccioni/arxiv_latest.txt)

> image generation uses, on average, over 60 times more energy than text generation (0.047 vs. 2.9 kWh) (src: luccioni/arxiv_latest.txt)

> charging the average smartphone requires 0.022 kWh of energy (src: luccioni/arxiv_latest.txt)

> Before January 2024, the EPA website estimated a smartphone charge to consume 0.012 kWh of energy, which was the number used for comparisons in an earlier version of this study. (src: luccioni/arxiv_latest.txt)

> the least efficient image generation model uses as much energy as 522 smartphone charges (11.49 kWh) (src: luccioni/arxiv_latest.txt)

> the different models examined in our study can vary by a factor of over 1450 in terms of the energy required to perform the same number of inferences (src: luccioni/arxiv_latest.txt)

Carbon (p7)

> the most carbon-intensive image generation model (stable-diffusion-xl-base-1.0) generates 1,594 grams of CO2eq for 1,000 inferences (src: luccioni/arxiv_latest.txt)

> the task structure accounts for more of the variation than the model size does (src: luccioni/arxiv_latest.txt)

Task-specific versus multi-purpose (Section 4.2.1, pp8-9)

> the difference is several orders of magnitude (src: luccioni/arxiv_latest.txt)

> the most efficient task-specific models emit 0.3g of CO2eq per 1,000 inferences for extractive question answering on a dataset like SciQ, multi-purpose models emit 10g for the same task (src: luccioni/arxiv_latest.txt)

(The sentence "several orders of magnitude" is the paper's own gloss on a log-scale figure; the example it gives, 0.3 g against 10 g, is a ratio of about 33.)

> task-specific sequence-to-sequence models generate 4-10g of CO2eq for 1,000 inferences, while multi-purpose models emit 20-30g for the same task (src: luccioni/arxiv_latest.txt)

> which is less than 3 times that of the multi-purpose models (2.36g for Flan-T5 base and 2.34g for BLOOMz-560M) (src: luccioni/arxiv_latest.txt)

Training versus inference (Section 4.3, pp12-13; Section 5). Table 5 of the paper gives training energy (kWh) 51,686 / 25,634 / 17,052 / 10,505 and finetuning energy 7,571 / 3,242 / 1,081 / 543 for BLOOMz-7B / 3B / 1B / 560M; the paper takes training energy from the BLOOM paper and finetuning energy from the BLOOMz paper, not from its own measurement.

> from around 200 million inferences for the smallest model, BLOOMz-560M, to over 590 million inferences for the biggest model, BLOOMz-7B (src: luccioni/arxiv_latest.txt)

> Training remains orders of magnitude more energy- and carbon- intensive than inference. (src: luccioni/arxiv_latest.txt)

Limits the authors state (p13-14)

> We recognize that our study is not representative of all deployment contexts and constraints (src: luccioni/arxiv_latest.txt)

> the choice of hardware and the numerical (i.e. floating point) precision of model parameters (src: luccioni/arxiv_latest.txt)

### 5.4 What it measures and does not measure

Measures. Operational energy (kWh) and the carbon that follows from it (CodeCarbon, with the AWS us-west-2 region intensity of 297.6 g CO2eq per kWh) of inference only, on a node of 8 NVIDIA A100-SXM4-80GB GPUs hosted on AWS, with one GPU used and the idle draw of the other seven included. Unit: 1,000 inferences on benchmark-dataset samples (3 datasets per task, 1,000 inferences each, 10 repeats), run sequentially without batching. 88 models, 10 tasks, 30 datasets. Task-specific models are the 8 most-downloaded Hugging Face models per task (80 finetuned models); multi-purpose models are 8 open models (Flan-T5 base, large, xl, xxl; BLOOMz 560M, 1B, 3B, 7B) used zero-shot on question answering, text classification and summarization. Year: experiments and download counts as of November 2023; published June 2024.

Does not measure. Training energy is not measured by the authors (figures for BLOOM and BLOOMz are taken from those papers); embodied hardware emissions, water use and rare-earth mining (the paper says these "have yet to be estimated" in its introduction); proprietary API models such as ChatGPT (parameter counts and hardware unknown; the paper uses ChatGPT only for usage figures); other hardware; quantization or distillation; production serving overheads such as batching.

### 5.5 What the evidence sheet says

Luccioni et al. is not on the sheet (E3-E8 are other sources, which I did not read for this group). The sheet's inertia line ("no source on this sheet") and its other "not established" lines do not bear on this paper.

### 5.6 Problems found

1. The abstract says multi-purpose generative architectures are "orders of magnitude more expensive". The body comparisons I quoted are smaller for several task pairs: about 30x for extractive question answering (0.3 g versus 10 g CO2eq per 1,000 inferences), about 2x to 8x for summarization (4-10 g versus 20-30 g), "less than 3 times" for the BERT question-answering model (0.70 g versus 2.34-2.36 g). The 1450x spread is across all models and tasks, driven mostly by image generation. A memo should not use "orders of magnitude" for text-to-text legal tasks without these qualifiers.
2. "1,000 inferences" are benchmark-dataset samples with short outputs (for text generation, the paper notes it generates 10 new tokens per input), not typical user-product queries, and not long legal documents.
3. Models are open models up to 11 billion parameters; commercial frontier models used in legal products are not measured.
4. Figures changed between versions on the smartphone comparison (0.012 versus 0.022 kWh); Table 2 did not change.
5. Published energy per query is hardware-, precision- and batching-dependent by the authors' own caveats; it cannot be read as a 2026 figure.

### 5.7 Open items

- The ACM published version was not reached; page numbers cited are arXiv v3's printed pages, which may differ from ACM pages 85-99.
- Some Table 2 values come from a text extraction of a table; the numbers match across v1, v2 and v3 text, but I did not view the table image.
- Table 3 per-model energy figures (Flan-T5 and BLOOMz models, 0.026 to 0.104 kWh per 1,000 inferences) were read in the PDF text but not quoted above as blockquotes.

---

## 6. Verification of quotes and thirty-second summary

Verification step. A script (`python3 -I`) extracted every blockquote line ending in `(src: ...)`, normalized typography and whitespace, split on " ... " ellipses, and checked each segment against the named text file. Result: 112 segments checked. 103 matched strictly. 9 did not match strictly, all for extraction reasons and not wording: (a) two ABA 512 quotes (Rule 1.1 passages on pp2-4) and one (self-learning tools, p6) have footnote-reference digits or interleaved footnote text inside the line in the PDF text, and the quotes above omit those digits; I re-read the surrounding lines of `lawnext.txt` (lines 81-82, 136-137, 312-314) and the words match; (b) six Luccioni quotes contain "CO2eq" where the PDF text has the math glyphs "𝐶𝑂 2𝑒𝑞", a footnote digit ("kWh4"), or a hyphenated line break ("ac- counts", "gener- ates"); I re-read lines 206-216, 299-309, 351-364 of `arxiv_latest.txt` and the words match. No quote was found to differ in wording. Items labeled "not re-quoted", "read from image", or "read from the v2 PDF" above are not covered by the script. Items labeled "not re-quoted", "read from image", or "read from the v2 PDF" above are not covered by the script.

Summary. ABA Opinion 512 (29 July 2024) reached PRIMARY text (Internet Archive copy of the ABA file, byte-identical to LawNext, text-identical to ACB); it ties generative AI use to existing duties, requires informed consent before inputting client information into "many of today's self-learning GAI tools" as of its publication (fn. 34), rests on Model Rules through August 2023 (fn. 4), and contains NO discussion of privilege waiver or work product (its one "privileged" is an e-discovery sentence), which matches the sheet's "not established". Rule 1.6(a), (c) and Comments [18]-[19] are quoted from the ABA page as archived (primary); the federalstatelaw copy is SECONDARY with matching rule text and LII does not host the ABA Rules. FRCP 26(b)(3) and 26(b)(5)(A)-(B) are quoted from LII, which matches the official 1 December 2025 pamphlet; Rule 26(b)(5)(B) sets a return-or-sequester procedure and the 2006 Committee Note says it "does not address" waiver. Dahl et al. reached journal full text (Internet Archive capture of OUP): 58% is ChatGPT 4 and 88% is Llama 2 for reference-based questions on randomly selected federal cases, but the journal abstract says only "at least 58%", v1 said 69%-88%, and the models are four 2023-era general LLMs asked closed-book, not legal products. Luccioni et al. is SECONDARY only (arXiv; ACM version 403): inference energy per 1,000 queries runs from 0.002 kWh (text classification) through 0.047 (text generation) to 2.907 (image generation), measured on A100 GPUs, 88 open and task-specific models, benchmark samples, no training, no proprietary models; "orders of magnitude" in the abstract is stronger than several body comparisons.
