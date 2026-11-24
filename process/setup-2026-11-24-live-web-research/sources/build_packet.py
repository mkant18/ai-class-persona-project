"""Reproduce the bounded, source-bound packet; no network or model calls."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTION = (
    "By the 2030 checkpoint and through 2035, is it likely that corporate clients will increasingly "
    "judge U.S. law firms partly on their AI stack and demonstrated proficiency with legal AI tools "
    "and integrations, including OpenAI and Anthropic offerings, alongside traditional legal expertise? "
    "Distinguish vendor-brand credentials from workflow competence, governance, independently checked "
    "quality and client value; distinguish actual selection criteria from marketing or stated intentions. "
    "Identify conditions, counterevidence and differences by matter type. Any likelihood assessment is "
    "conditional and uncalibrated; a panel vote is not a probability or a finding."
)

# Short excerpts are quoted; all other source-derived statements are labeled paraphrase.
ROWS = [
    {
        "id": "S1", "title": "The Transparency Gap: In-house Counsel Lack Clarity on Law Firms' AI Use",
        "author": "Blake E. Garcia and Mauro Whiteman (Association of Corporate Counsel)",
        "published": "2025-11-05",
        "locator": "https://corporatecounselnow.com/transparency-gap-house-counsel-lack-clarity-law-firms-ai-use",
        "read_scope": "partial text: article opening, Why transparency matters, Missed opportunities for collaboration, What in-house counsel can do now (web lines 43-80)",
        "excerpt": "Which tools are being used? On what types of matters? How is accuracy validated?",
        "excerpt_locator": "What in-house counsel can do now, first numbered item",
        "paraphrase": "ACC reports its 2025 survey found 59% of respondents did not know whether their outside counsel used GenAI; 80% neither required nor encouraged it. Among the 37% reporting some or all outside firms used GenAI, 59% saw no clear savings. The authors recommend AI questions in engagement, guidelines and RFPs, including tool identity and accuracy checks. These recommendations are not measured adoption of procurement criteria.",
        "limits": "ACC/Everlaw survey summary, not respondent-level data. Underlying report and two linked procurement resources returned 403. Global in-house population, not established U.S.-only or representative sample. Legal-tech sponsor interest; 2025 snapshot.",
        "grade": "VI for reported descriptive survey; VII for authors' recommendations",
        "conflict": "ACC membership organization; underlying survey partnered with legal-tech vendor Everlaw.",
        "role": "direct procurement mechanism plus counterevidence on actual client demands",
    },
    {
        "id": "S2", "title": "AI and legal advice: Why client expectations are reshaping law firm strategy",
        "author": "Chambers and Partners", "published": "2026; exact publication date not visible in inspected article text",
        "locator": "https://chambers.com/thought-leadership/ai-legal-advice-client-expectations-law-firms",
        "read_scope": "partial text: main article introduction and sections on pricing, matter types and client-facing capability (web lines 264-303)",
        "excerpt": "clients expect AI literacy at the partner level",
        "excerpt_locator": "AI legal advice is a client-facing capability, not a back-office function, first paragraph",
        "paraphrase": "Chambers says its USA Guide 2026 research includes clients choosing firms whose AI strategies emphasize cost reduction and efficient service, and seeking partner engagement rather than a marketing claim. Its account differentiates process-heavy tasks from complex legal judgment, where clients remain cautious. It describes expectations around governance, risk and commercially useful advice; it does not demonstrate a preference for a particular model brand.",
        "limits": "Publisher's qualitative summary of its own client research. Sample size, sampling frame, response rate and causal design were not supplied in inspected sections. Do not infer population prevalence, selection effect size or causality. Some wording is commentary/prediction.",
        "grade": "VI descriptive client-research summary; VII interpretation",
        "conflict": "Chambers sells legal rankings and market intelligence.",
        "role": "U.S.-specific evidence of client evaluation and matter differentiation",
    },
    {
        "id": "S3", "title": "AI and Outside Counsel: The Gap Between What GCs Expect and What Firms Deliver",
        "author": "Rebecca Oag (Mitratech / AdvanceLaw)", "published": "2026-11-18",
        "locator": "https://mitratech.com/en-gb/resource-hub/blog/ai-outside-counsel-guidelines-gc-expectations/",
        "read_scope": "partial text: key findings and article sections on billing, guidelines, expectations and next steps (web lines 295-358)",
        "excerpt": "about a third say yes, a third say no or not yet, and the rest say it depends on the matter",
        "excerpt_locator": "Key findings from the AdvanceLaw GC survey, item 4",
        "paraphrase": "The article reports divided GC expectations on AI affecting outside-counsel selection or management in the next year. It describes strong expectations of efficiency savings but limited observed billing changes, few AI-specific engagement provisions and fewer than half discussing AI with firms. It highlights disclosure of tools, data flow, non-training environments and concrete matter-level results.",
        "limits": "Vendor's survey account; inspected article gives no sample size, field dates, response rate or U.S.-only breakdown. Its claims are reported perceptions, not audited bills or actual hiring decisions. Unspecified denominators preclude broad extrapolation.",
        "grade": "VI descriptive survey summary with substantial method gaps; VII recommendations",
        "conflict": "Mitratech sells legal operations and outside counsel management products.",
        "role": "recent, directly relevant counterevidence on timing and implementation",
    },
    {
        "id": "S4", "title": "Litigation preparedness — 2026 Annual Litigation Trends Survey",
        "author": "Norton Rose Fulbright", "published": "2026-01 (URL month; day not established)",
        "locator": "https://www.nortonrosefulbright.com/en-us/insights/publications/2026/01/litigation-preparedness",
        "read_scope": "partial text: survey overview and AI and legal technology section (web lines 0-23); linked full report unavailable",
        "excerpt": "The average level of support for that use on a scale of 1 to 5",
        "excerpt_locator": "AI and legal technology, final paragraph",
        "paraphrase": "The firm reports mean support for outside counsel's GenAI use of 3.87/5, compared with 3.84 the prior year. Supporters cite cost and time efficiencies (37% each), staffing efficiencies (29%) and accuracy (27%). The same account reports 59% found managing AI-related litigation risks challenging. These measures concern receptivity and perceived benefits, not vendor certification or law-firm selection outcomes.",
        "limits": "Primary publisher summary; full report download returned cache miss. Sample and weighting not inspected. Do not treat the 0.03 mean change as statistically significant or equate reported accuracy expectations with measured accuracy.",
        "grade": "VI descriptive survey summary",
        "conflict": "Law firm markets its own services and expertise.",
        "role": "receptivity, cost mechanism and risk counterweight",
    },
    {
        "id": "S5", "title": "Turning law firm AI strategies into practice: Findings from the 2026 Stand-out Lawyers Survey",
        "author": "Zach Warren (Thomson Reuters Institute)", "published": "2026-08-06",
        "locator": "https://www.thomsonreuters.com/en/institute/reports/turning-law-firm-ai-strategies-into-practice",
        "read_scope": "partial text: introduction, strategy/confidence and client-conversation sections (web lines 9-60 and 71-117)",
        "excerpt": "The client does not need a tour of the firm's AI stack",
        "excerpt_locator": "How to talk to clients about AI, concluding paragraph (web line 102)",
        "paraphrase": "TRI describes 116 interviews with firm leaders/managing partners and 2,527 interviews with lawyers selected as stand-out performers by clients. Nearly 80% of stand-out lawyers believed their practice had an AI integration plan, while fewer than half were confident about their practice's future success as AI integrates. The author's client-conversation guidance emphasizes observable improvements in speed, clarity, safety and usefulness over a technical stack presentation.",
        "limits": "Selected high-performing lawyer population and firm interviews; not a randomized U.S. client procurement study. The stack-versus-value sentence is author guidance, not an experimentally measured preference. Source is also a legal-AI vendor.",
        "grade": "VI interviews/descriptive research; VII commercial guidance",
        "conflict": "Thomson Reuters sells CoCounsel and legal information products.",
        "role": "distinguishes stack ownership from demonstrated client value",
    },
    {
        "id": "S6", "title": "Formal Opinion 512: Generative Artificial Intelligence Tools",
        "author": "ABA Standing Committee on Ethics and Professional Responsibility", "published": "2024-07-29",
        "locator": "https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf",
        "read_scope": "partial text: PDF pp. 1-3, 7-8, 10-11 and 14-15 relevant passages; not complete opinion/cited authorities",
        "excerpt": "lawyers need not become GAI experts",
        "excerpt_locator": "p. 2, II.A Competence",
        "paraphrase": "The opinion calls for reasonable understanding of the specific tool's capabilities and limits, continuing competence, attention to terms/privacy and access to client information, staff training and vendor supervision. It distinguishes ordinary learning costs from a client's explicit request for a specific unfamiliar tool. The relevant competence is not described as obtaining a named vendor certificate.",
        "limits": "ABA interpretation of Model Rules, not itself binding law in every U.S. jurisdiction. The opinion's footnote 4 uses Model Rules amended through August 2023. No state adoption, later treatment, court order or client-specific legal assessment completed. Normative duties do not prove procurement behavior.",
        "grade": "VII professional committee opinion; primary normative source, not empirical evidence",
        "conflict": "Professional association guidance; no empirical validation implied.",
        "role": "competence, confidentiality and responsibility constraints",
    },
    {
        "id": "S7", "title": "OpenAI for law firms — Bring frontier intelligence to your law firm",
        "author": "OpenAI", "published": "undated live product page; retrieved 2026-11-24",
        "locator": "https://openai.com/solutions/industries/law/",
        "read_scope": "partial text: offering, access, controls and integration sections (web lines 19-62 and partner listings 65-121)",
        "excerpt": "Initially available to selected law firms through Trusted Access in ChatGPT and Codex.",
        "excerpt_locator": "Introducing Astra for Law",
        "paraphrase": "The page advertises Astra for Law, combining a named model with legal settings, tools and context; access is limited to eligible lawyers and supervised personnel at eligible firms. It markets embedding firm precedents and methods, legal-provider integrations, API zero retention and an enterprise human-review posture. These are product statements, not independent validation of legal quality or evidence that clients select firms on this brand.",
        "limits": "Vendor marketing, account/plan eligibility and controls not tested. Do not infer universal access, every plan's privacy terms, accuracy or procurement preference. Mention of Astra in evidence does not authorize using it as this project's runtime model.",
        "grade": "VII vendor product description",
        "conflict": "OpenAI sells the offering described.",
        "role": "verifies named legal offering exists; distinguishes access/integration from proficiency",
    },
    {
        "id": "S8", "title": "Claude Marketplace — Connectors and plugins (Legal filter)",
        "author": "Anthropic", "published": "undated live directory; retrieved 2026-11-24",
        "locator": "https://claude.com/marketplace/connectors-plugins?categories=legal",
        "read_scope": "partial text: directory legal-filter listings for CoCounsel Legal, CourtListener, Harvey, iManage Work, Clio and NetDocuments (web lines 157-258)",
        "excerpt": "Thomson Reuters CoCounsel Legal, in Claude",
        "excerpt_locator": "CoCounsel Legal listing",
        "paraphrase": "Anthropic's directory lists integrations with CoCounsel Legal, CourtListener, Harvey, iManage Work, Clio and NetDocuments. This establishes advertised connections between a general AI platform and legal research, matter and document systems. Listing a connector does not establish the user's license, deployment quality, firm proficiency or client preference.",
        "limits": "Vendor directory, not hands-on test or independent effectiveness audit. Directory labels such as Anthropic verified are the vendor's designation, not this research's security certification. No evidence here that these integrations are exclusive to one foundation-model provider.",
        "grade": "VII vendor product directory",
        "conflict": "Anthropic and listed partners sell related offerings.",
        "role": "actual legal ecosystem and integration layer; brand exclusivity unestablished",
    },
    {
        "id": "S9", "title": "Using Claude for Legal Work: Privilege, Confidentiality, and How to Think About Configuration",
        "author": "Anthropic (Claude Help Center)", "published": "page states perspective as of June 2026; update badge says over three weeks ago",
        "locator": "https://support.claude.com/en/articles/15707726-using-claude-for-legal-work-privilege-confidentiality-and-how-to-think-about-configuration",
        "read_scope": "partial text: product configuration, considerations and closing limitation (web lines 56-84); legal-case discussion not relied on",
        "excerpt": "This is Anthropic's perspective on our own products and the public record; it isn't legal advice",
        "excerpt_locator": "introductory limitation (web line 44)",
        "paraphrase": "Anthropic distinguishes commercial no-training defaults, configurable retention, endpoint/model eligibility for zero retention, possible safety-review exceptions and in-tenancy arrangements. It recommends considering contractual terms, data sensitivity, lawyer supervision and source verification. This shows that configuration and governing terms are separate dimensions from simply choosing a brand.",
        "limits": "Vendor's product/legal interpretation, not independent audit or advice. Referenced cases and their subsequent treatment were not checked and are not admitted as legal authorities. Effective settings for any particular account remain unverified.",
        "grade": "VII vendor guidance",
        "conflict": "Anthropic describes its own products and legal position.",
        "role": "governance, data handling and verification as separate evaluation criteria",
    },
]

LIMITATIONS = (
    "Exploratory source packet retrieved 2026-11-24, not a systematic review or human-verified finding. "
    "Sources contain public survey summaries, professional guidance and vendor statements; no audited "
    "client selection microdata, causal estimate, validated vendor-proficiency credential or calibrated "
    "2030/2035 forecast. Distinguish sources from one ecosystem and avoid counting repeat summaries as "
    "independent studies. All source text below consists of attributed short quotations and explicit "
    "coordinator paraphrases, not full original documents. Unsupported claims must say not in source. "
    "Human claim disposition remains pending. New hearing analysis must not be presented as Michael's conclusions."
)

def main():
    sources = []
    cards = []
    for row in ROWS:
        if len(row["excerpt"].split()) > 25:
            raise ValueError("quote budget")
        body = (f"Author/publisher: {row['author']}. Publication: {row['published']}. Retrieved: 2026-11-24.\n"
                f"Verified short quotation ({row['excerpt_locator']}): {row['excerpt']!r}\n"
                f"Coordinator paraphrase of inspected source: {row['paraphrase']}\n"
                f"Limitations: {row['limits']}\nSource role: {row['role']}.")
        sources.append({key: row[key] for key in ("id", "title", "locator", "read_scope")} | {"text": body})
        cards.append({key: value for key, value in row.items() if key not in {"paraphrase", "excerpt", "limits"}} | {
            "acquired": "2026-11-24", "existence": "official publisher page opened and supporting passage inspected",
            "claim_support": "bounded to source assertions and recorded read scope; human verification pending",
            "doi": None, "retraction_status": "not_checked: DOI-less non-journal sources; no retraction database attestation",
            "corrections": "No correction notice observed in inspected supporting passages; no exhaustive revision-history check",
            "predatory_journal_checks": "not applicable: no journal articles admitted",
            "source_text_sha256": hashlib.sha256(body.encode()).hexdigest(),
            "original_capture": "short quotation in source-packet.json; no full-page capture retained",
        })
    packet = {"question": QUESTION, "sources": sources, "limitations": LIMITATIONS}
    encoded = json.dumps(packet, ensure_ascii=False, indent=2) + "\n"
    if len(encoded) > 20000:
        raise ValueError("packet too large")
    (HERE.parent / "source-packet.json").write_text(encoded, encoding="utf-8", newline="\n")
    (HERE / "source-cards.json").write_text(json.dumps(cards, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    (HERE / "packet-hash.json").write_text(json.dumps({"file": "../source-packet.json", "sha256": hashlib.sha256(encoded.encode()).hexdigest(), "bytes": len(encoded.encode()), "sources": len(sources)}, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {len(sources)} source cards; packet {len(encoded.encode())} bytes")

if __name__ == "__main__":
    main()
