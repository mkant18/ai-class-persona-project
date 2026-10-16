# revision-2026-10-15-planning-word-zotero - Word planning document and Zotero sources

Date: 15 October 2026, America/New_York. Kind: revision and source-library filing.
Base commit: 706ddd8907804d944931d3f0bca36e3496a7e609.
Notion parent: https://app.notion.com/p/3f9550ccf4a7813a8e4dc51ccc582f48.
Status: completed artifacts; destination receipts separate.

## Purpose and scope

Exact follow-up requests: "Sorry, make it a word docx. And please add all the sources to my Zotero" and "Also, reference the GitBook".

## Process and changes

Created Word v0.2 from v0.1 without substantive rewriting; added GitBook project brief and research-method citations plus live-access limitation. Preserved historical PDF and v0.1. Six bibliographic sources saved in Zotero My Library with AI Outcomes and planning-document-v0.2 tags. Local API read returned 403; used installed Zotero connector API after examining its actual implementation. Before/after SQLite copies, including WAL, were queried read-only for duplicate checking and verification; no direct database writes or preference changes. No preexisting matching title, DOI, or URL found. Six unique imported entries confirmed. Connector session moved imported entries from initially selected unrelated collection to library root. Cloud synchronization not checked. Bibliographic records and links saved; no claim that full source PDFs were attached.

## Decisions and status

User authorized Word conversion, Zotero additions and GitBook referencing. No new research conclusion, role assignment, case question or human source attestation. Research claims retain v0.1 source limits and pending human disposition. GitBook materials are project metadata, not independent empirical evidence.

## Verification and limitations

Documents skill applied. Bundled render_docx.py attempted; failed because LibreOffice soffice.exe absent. Diagnosed actual failure, then exported the final DOCX through installed Microsoft Word in a separate hidden COM instance and rendered that PDF with bundled pypdfium2. Verified three pages and inspected every page image. Corrected inherited title font/theme/border and reference typography; rerendered final version. Final title black, no decorative line; all six references fit page three. Human review pending.

GitBook brief and method refreshed from repository-backed versions; live web opens of both rendered URLs returned Internal Error. Live freshness unverified. Metadata input paths: docs/project-brief.md, docs/legal-research-method.md, docs/README.md and docs/gitbook-metadata.md at base commit. Academic-research-suite source checks remain recorded in revision-2026-10-15-planning-document-sources.md. No new empirical claim added.

## Exact inputs and artifacts

Exact revised prose, builder, Zotero request and verification follow. DOCX binary preserved in repository; exact prose and generation code mirrored below. Notion contains prose/code/metadata rather than a binary DOCX attachment. Temporary QA images and unrelated private database snapshots excluded from publication. Unrelated local work preserved.

### writing/planning-document-2026-10-15-v0.2.md

SHA-256: 9a7c4339ffc8fd8a585edce27d708a2b69b0cd2c4afcc1a9fb4ec41060652a9f

````text
# AI Outcomes and Plausible Futures for the Legal Profession

Michael Kanter | Proposed project plan | 15 October 2026 | Draft v0.2

I propose to examine how artificial intelligence could reorganize U.S. legal services through 2035, with a checkpoint in 2030. My central question is: under what conditions could AI change who performs legal work, who verifies its quality, and who bears responsibility for its consequences? Corporate legal services will provide the main institutional setting. Access to justice, lawyer formation, and courts will serve as tests of the wider consequences of changes in corporate practice. The project will produce an evidence-based comparison of plausible futures, with explicit assumptions and indicators that could distinguish them. Its scope and proposed procedures follow the project brief and research method maintained in GitBook.[5,6]

My working hypothesis is that the allocation of verification and responsibility may explain differences among these futures better than technical capability alone. Faster drafting may have limited institutional effects if checking the work remains expensive, clients resist new arrangements, or organizations cannot allocate responsibility for errors. Conversely, reliable tools and affordable oversight could support substantial changes in staffing, pricing, and service delivery. These are propositions to investigate. I will test them against competing explanations centered on capability, cost, regulation, and organizational inertia.

Existing research provides reasons to examine both change and constraint. Choi, Monahan, and Schwarcz's randomized study of law students using GPT-4 reported consistent speed gains but only slight and inconsistent improvements in legal-analysis quality.[1] A later study by Schwarcz and colleagues reports quality improvements with a retrieval-based legal tool and a reasoning model in its tested student tasks.[2] Dahl and colleagues document legal hallucinations in the public-facing models and case-law questions they studied.[3] These studies address different systems and tasks; their findings cannot be combined into a single measure of current legal AI performance or extrapolated directly to corporate practice in 2035.

Professional obligations provide another starting point. ABA Formal Opinion 512 discusses task-dependent independent verification and lawyers' continuing responsibility when using generative AI.[4] I will treat this as professional guidance interpreting the Model Rules, while separately investigating applicable jurisdiction-specific law. Together, the empirical studies and ethical guidance motivate an inquiry into whether improvements in production translate into changes in the organization of legal services, and under what conditions.

<!-- pagebreak -->

I will begin with a focused, exploratory literature and authority review. The initial search will cover empirical studies of legal AI, corporate legal workflows and purchasing, verification costs, professional regulation, and organizational adoption. I will prioritize primary authorities, original studies, and documented institutional evidence, while seeking contrary and null findings. For each source, I will record its date, jurisdiction, method, tool version where relevant, actual read scope, and limitations. A claim register will separate observed conditions, proposed causal pathways, speculative endpoints, and normative recommendations. This review will not be described as systematic without a separate protocol and sufficiently complete execution.

The next stage will translate that evidence into comparable scenarios. I will select a bounded set of corporate legal tasks, potentially including legal research, contract review, and first-draft preparation, once the evidence supports a manageable comparison. For each task, I will examine who produces the work, what checking requires, who authorizes reliance, and who absorbs mistakes. Each scenario will use the same dimensions at 2030 and 2035: capability, total cost including review, responsibility, client incentives, regulation, and institutional resistance. I will identify observable signals and conditions that would weaken each pathway rather than assign unsupported probabilities.

The scenario analysis will then examine consequences beyond corporate clients. For access to justice, I will ask whether lower production costs translate into affordable, usable help and meaningful recourse when advice fails. For lawyer formation, I will examine how changes in junior work could affect the development of judgment and verification skills. For courts, I will consider how altered legal production could affect submissions and review burdens. These are consequence tests and research questions, not predictions that these outcomes will occur.

I also propose to use structured AI deliberation to expose assumptions and objections. The planned design includes independent writer submissions, one controlled exchange, and subsequent assessment by the confirmed nine-member chamber panel acting as jury. Writer assignments and writer-to-jury exposure rules remain unresolved. Before any substantive run, I will supply the first case question, settle those roles, freeze the evidence and evaluation rubric, and require verified technical isolation. The chamber's staged argument and sealed ballots will remain distinct from the writers' exchange. Recommendations and dissent will be retained, but votes will not establish factual truth or the probability of a future.

<!-- pagebreak -->

An exploratory comparison with a single-writer baseline will use the same frozen question, evidence, and output constraint. I will compare source fidelity, causal reasoning, treatment of counterevidence, and the burden of human verification. Because model behavior, available budgets, and exposure can complicate comparison, I will document these conditions and avoid claiming that this exercise proves the superiority of a deliberative method.

The work will proceed through four milestones: a scoped evidence and claim register; a scenario framework with rival explanations; a documented deliberation and baseline comparison once prerequisites are met; and a paper integrating the scenario analysis with a methods appendix. The appendix will identify systems, material prompts, source checks, accepted and rejected recommendations, protocol departures, and human overrides. Exact research artifacts will be preserved in the project's versioned archive. This sequence is provisional; no calendar deadlines or completed experiments are assumed.

I will remain the sole author and make the synthesis and conclusions. Before factual or legal claims enter the manuscript, I or an explicitly designated human verifier will check them against underlying sources and record their disposition. I will also record whether each AI recommendation is retained, revised, or rejected, with reasons for overrides. The intended contribution is a conditional account of how legal institutions could change and what evidence would favor one pathway over another. If capability gains or institutional constraints explain the differences better than verification and responsibility, the paper will revise its hypothesis accordingly.

## Selected references

[1] Jonathan H. Choi, Amy B. Monahan & Daniel Schwarcz, *Lawyering in the Age of Artificial Intelligence*, 109 Minnesota Law Review 147 (2024). https://doi.org/10.24926/265535.4225

[2] Daniel Benjamin Schwarcz, Sam Manning, J.J. Prescott, Patrick Barry, David R. Cleveland & Beverly Rich, *AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice*, 3 Journal of Law & Empirical Analysis 220 (2026). https://scholarship.law.umn.edu/faculty_articles/1207/

[3] Matthew Dahl, Varun Magesh, Mirac Suzgun & Daniel E. Ho, *Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models*, 16 Journal of Legal Analysis 64-93 (2024). https://doi.org/10.1093/jla/laae003

[4] ABA Standing Committee on Ethics and Professional Responsibility, *Formal Opinion 512: Generative Artificial Intelligence Tools* (29 July 2024), section II.A, pp. 3-4. https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf


[5] Michael Kanter, *AI Outcomes Research Brief*, v0.1 (15 October 2026), GitBook project documentation. https://mk-hls.gitbook.io/mk-hls-docs/process/methods/project-brief

[6] Michael Kanter, *Legal Profession Scenario Research Method*, v0.1 (15 October 2026), GitBook project documentation. https://mk-hls.gitbook.io/mk-hls-docs/process/methods/legal-research-method

GitBook references checked against repository-backed versions at commit 706ddd8; live rendered-page access could not be verified.

````

### tmp/pdfs/build_word_plan.py

SHA-256: 5a1c8570ce19a74603a8653cf7aecb82b0a791cb40bf4c6aeb87577b3fc2d235

````text
from pathlib import Path
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

root=Path('M:/Coding_Projects/ai_ap_outcomes')
text=(root/'writing/planning-document-2026-10-15-v0.1.md').read_text(encoding='utf-8')
text=text.replace('Draft v0.1','Draft v0.2')
text=text.replace('The project will produce an evidence-based comparison of plausible futures, with explicit assumptions and indicators that could distinguish them.','The project will produce an evidence-based comparison of plausible futures, with explicit assumptions and indicators that could distinguish them. Its scope and proposed procedures follow the project brief and research method maintained in GitBook.[5,6]')
text+='''

[5] Michael Kanter, *AI Outcomes Research Brief*, v0.1 (15 October 2026), GitBook project documentation. https://mk-hls.gitbook.io/mk-hls-docs/process/methods/project-brief

[6] Michael Kanter, *Legal Profession Scenario Research Method*, v0.1 (15 October 2026), GitBook project documentation. https://mk-hls.gitbook.io/mk-hls-docs/process/methods/legal-research-method

GitBook references checked against repository-backed versions at commit 706ddd8; live rendered-page access could not be verified.
'''
(root/'writing/planning-document-2026-10-15-v0.2.md').write_text(text,encoding='utf-8')
doc=Document()
sec=doc.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.top_margin=Inches(.65);sec.bottom_margin=Inches(.65)
sec.left_margin=Inches(.85);sec.right_margin=Inches(.85)
for name in ['Normal','Title','Heading 1']:
 style=doc.styles[name];style.font.name='Times New Roman';style.font.color.rgb=RGBColor(0,0,0)
 for element in list(style.element.iter(qn('w:pBdr'))):element.getparent().remove(element)
 for element in style.element.iter(qn('w:rFonts')):
  for key in list(element.attrib):
   if 'Theme' in key:del element.attrib[key]
  for key in ['ascii','hAnsi','eastAsia','cs']:element.set(qn('w:'+key),'Times New Roman')
normal=doc.styles['Normal'];normal.font.size=Pt(11.5)
normal.paragraph_format.line_spacing=Pt(15)
normal.paragraph_format.space_after=Pt(10)
doc.styles['Title'].font.size=Pt(17)
doc.styles['Title'].paragraph_format.space_after=Pt(10)
doc.styles['Heading 1'].font.size=Pt(12)
def rich(p,s):
 for part in re.split(r'(https://\S+|\*[^*]+\*)',s):
  if part.startswith('https://'):
   h=OxmlElement('w:hyperlink');h.set(qn('r:id'),p.part.relate_to(part,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True))
   r=OxmlElement('w:r');t=OxmlElement('w:t');t.text=part;r.append(t);h.append(r);p._p.append(h)
  elif part.startswith('*') and part.endswith('*'):p.add_run(part[1:-1]).italic=True
  else:p.add_run(part)
for i,b in enumerate(text.strip().split('\n\n')):
 b=b.strip()
 if b=='<!-- pagebreak -->':doc.add_page_break();continue
 p=doc.add_paragraph(style='Title' if b.startswith('# ') else 'Heading 1' if b.startswith('## ') else 'Normal')
 rich(p,re.sub(r'^#{1,2} ','',b))
 if b.startswith('# '):
  for r in p.runs:r.font.name='Times New Roman';r.font.size=Pt(17);r.bold=True
 if i==1:
  for r in p.runs:r.font.size=Pt(10)
 if re.match(r'^\[\d\]',b) or b.startswith('GitBook references'):
  p.paragraph_format.line_spacing=Pt(10.5);p.paragraph_format.space_after=Pt(6)
  for r in p.runs:r.font.size=Pt(9)
  for r in p._p.findall('.//'+qn('w:hyperlink')+'/'+qn('w:r')):
   rp=OxmlElement('w:rPr');sz=OxmlElement('w:sz');sz.set(qn('w:val'),'18');rp.append(sz);r.insert(0,rp)
foot=sec.footer.paragraphs[0]
foot.paragraph_format.space_after=Pt(0)
foot.add_run('Michael Kanter | Project plan | Draft v0.2\t')
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');foot._p.append(field)
for r in foot.runs:r.font.size=Pt(9)
doc.core_properties.author='Michael Kanter'
doc.core_properties.title='AI Outcomes and Plausible Futures for the Legal Profession'
out=root/'output/docx/ai-outcomes-planning-document-v0.2.docx'
out.parent.mkdir(parents=True,exist_ok=True);doc.save(out)
print(out)

````

### tmp/pdfs/add_plan_zotero.py

SHA-256: ff4fa11121d454e26cd91d42fba62f06a2f663153e2cbd5c0b13626866b45ae7

````text
import json,uuid,urllib.request,sqlite3,shutil
from pathlib import Path
root=Path('M:/Coding_Projects/ai_ap_outcomes')
def authors(names):return [{'creatorType':'author','firstName':first,'lastName':last} for first,last in names]
items=[
 {'itemType':'journalArticle','title':'Lawyering in the Age of Artificial Intelligence','creators':authors([('Jonathan H.','Choi'),('Amy B.','Monahan'),('Daniel','Schwarcz')]),'publicationTitle':'Minnesota Law Review','volume':'109','issue':'1','pages':'147','date':'2024','DOI':'10.24926/265535.4225','url':'https://scholarship.law.umn.edu/minnlrev/vol109/iss1/3/'},
 {'itemType':'journalArticle','title':'AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice','creators':authors([('Daniel Benjamin','Schwarcz'),('Sam','Manning'),('J.J.','Prescott'),('Patrick','Barry'),('David R.','Cleveland'),('Beverly','Rich')]),'publicationTitle':'Journal of Law & Empirical Analysis','volume':'3','pages':'220','date':'2026','url':'https://scholarship.law.umn.edu/faculty_articles/1207/'},
 {'itemType':'journalArticle','title':'Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models','creators':authors([('Matthew','Dahl'),('Varun','Magesh'),('Mirac','Suzgun'),('Daniel E.','Ho')]),'publicationTitle':'Journal of Legal Analysis','volume':'16','issue':'1','pages':'64-93','date':'2024-06-26','DOI':'10.1093/jla/laae003','url':'https://academic.oup.com/jla/article/16/1/64/7699227'},
 {'itemType':'report','title':'Formal Opinion 512: Generative Artificial Intelligence Tools','creators':[{'creatorType':'author','lastName':'ABA Standing Committee on Ethics and Professional Responsibility','fieldMode':1}],'institution':'American Bar Association','reportNumber':'512','date':'2024-07-29','url':'https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf'},
 {'itemType':'webpage','title':'AI Outcomes Research Brief','creators':authors([('Michael','Kanter')]),'websiteTitle':'GitBook project documentation','date':'2026-10-15','url':'https://mk-hls.gitbook.io/mk-hls-docs/process/methods/project-brief','extra':'Version 0.1. Consulted repository-backed docs/project-brief.md at commit 706ddd8. Live rendered-page access unverified.'},
 {'itemType':'webpage','title':'Legal Profession Scenario Research Method','creators':authors([('Michael','Kanter')]),'websiteTitle':'GitBook project documentation','date':'2026-10-15','url':'https://mk-hls.gitbook.io/mk-hls-docs/process/methods/legal-research-method','extra':'Version 0.1. Consulted repository-backed docs/legal-research-method.md at commit 706ddd8. Live rendered-page access unverified.'},
]
def snapshot(name):
 folder=root/'tmp/pdfs'/name;folder.mkdir(exist_ok=True)
 for suffix in ['','-wal','-shm']:
  src=Path('C:/Users/micha/Zotero')/('zotero.sqlite'+suffix)
  if src.exists():shutil.copy2(src,folder/('zotero.sqlite'+suffix))
 c=sqlite3.connect(folder/'zotero.sqlite')
 rows=c.execute("SELECT i.key,f.fieldName,v.value FROM items i JOIN itemData d USING(itemID) JOIN fields f USING(fieldID) JOIN itemDataValues v USING(valueID) WHERE i.libraryID=1 AND f.fieldName IN ('title','DOI','url') AND i.itemID NOT IN (SELECT itemID FROM deletedItems)").fetchall()
 c.close();return rows
before=snapshot('zotero-before')
existing={v.casefold():key for key,field,v in before if field in ['title','DOI','url']}
new=[item for item in items if not any(str(item.get(f,'')).casefold() in existing for f in ['title','DOI','url'] if item.get(f))]
for i,item in enumerate(new):item.update({'id':f'plan-source-{i+1}','attachments':[],'tags':[{'tag':'AI Outcomes'},{'tag':'planning-document-v0.2'}]})
session='ai-outcomes-'+str(uuid.uuid4())
payload={'sessionID':session,'items':new,'uri':'https://mk-hls.gitbook.io/mk-hls-docs'}
(root/'tmp/pdfs/zotero-plan-import.json').write_text(json.dumps(payload,indent=2),encoding='utf-8')
opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def post(endpoint,data):
 req=urllib.request.Request('http://127.0.0.1:23119/connector/'+endpoint,data=json.dumps(data).encode(),headers={'Content-Type':'application/json','X-Zotero-Connector-API-Version':'3'})
 with opener.open(req,timeout=30) as r:return {'status':r.status,'body':r.read().decode()}
responses=[]
if new:
 responses.append(post('saveItems',payload))
 responses.append(post('updateSession',{'sessionID':session,'target':'L1','tags':['AI Outcomes','planning-document-v0.2']}))
after=snapshot('zotero-after')
verified=[]
for item in items:
 keys={key for key,field,value in after if field=='title' and value.casefold()==item['title'].casefold()}
 assert len(keys)==1,(item['title'],keys)
 key=next(iter(keys));verified.append({'title':item['title'],'key':key,'libraryID':1,'url':item['url']})
receipt={'newItems':len(new),'alreadyPresent':len(items)-len(new),'destination':'My Library','tags':['AI Outcomes','planning-document-v0.2'],'responses':responses,'verifiedItems':verified,'verification':'Read-only database copies including WAL; six unique live item titles verified after connector save. No direct writes to database. Cloud sync not verified.'}
(root/'tmp/pdfs/zotero-plan-receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))

````

### tmp/pdfs/zotero-plan-import.json

SHA-256: 94c1598911ffad66727431bfb33d5f4d39b22143cac4773cfbd27f7386608b0c

````text
{
  "sessionID": "ai-outcomes-67e9509f-5824-4f32-8ed2-6ca9a6b13e83",
  "items": [
    {
      "itemType": "journalArticle",
      "title": "Lawyering in the Age of Artificial Intelligence",
      "creators": [
        {
          "creatorType": "author",
          "firstName": "Jonathan H.",
          "lastName": "Choi"
        },
        {
          "creatorType": "author",
          "firstName": "Amy B.",
          "lastName": "Monahan"
        },
        {
          "creatorType": "author",
          "firstName": "Daniel",
          "lastName": "Schwarcz"
        }
      ],
      "publicationTitle": "Minnesota Law Review",
      "volume": "109",
      "issue": "1",
      "pages": "147",
      "date": "2024",
      "DOI": "10.24926/265535.4225",
      "url": "https://scholarship.law.umn.edu/minnlrev/vol109/iss1/3/",
      "id": "plan-source-1",
      "attachments": [],
      "tags": [
        {
          "tag": "AI Outcomes"
        },
        {
          "tag": "planning-document-v0.2"
        }
      ]
    },
    {
      "itemType": "journalArticle",
      "title": "AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice",
      "creators": [
        {
          "creatorType": "author",
          "firstName": "Daniel Benjamin",
          "lastName": "Schwarcz"
        },
        {
          "creatorType": "author",
          "firstName": "Sam",
          "lastName": "Manning"
        },
        {
          "creatorType": "author",
          "firstName": "J.J.",
          "lastName": "Prescott"
        },
        {
          "creatorType": "author",
          "firstName": "Patrick",
          "lastName": "Barry"
        },
        {
          "creatorType": "author",
          "firstName": "David R.",
          "lastName": "Cleveland"
        },
        {
          "creatorType": "author",
          "firstName": "Beverly",
          "lastName": "Rich"
        }
      ],
      "publicationTitle": "Journal of Law & Empirical Analysis",
      "volume": "3",
      "pages": "220",
      "date": "2026",
      "url": "https://scholarship.law.umn.edu/faculty_articles/1207/",
      "id": "plan-source-2",
      "attachments": [],
      "tags": [
        {
          "tag": "AI Outcomes"
        },
        {
          "tag": "planning-document-v0.2"
        }
      ]
    },
    {
      "itemType": "journalArticle",
      "title": "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models",
      "creators": [
        {
          "creatorType": "author",
          "firstName": "Matthew",
          "lastName": "Dahl"
        },
        {
          "creatorType": "author",
          "firstName": "Varun",
          "lastName": "Magesh"
        },
        {
          "creatorType": "author",
          "firstName": "Mirac",
          "lastName": "Suzgun"
        },
        {
          "creatorType": "author",
          "firstName": "Daniel E.",
          "lastName": "Ho"
        }
      ],
      "publicationTitle": "Journal of Legal Analysis",
      "volume": "16",
      "issue": "1",
      "pages": "64-93",
      "date": "2024-06-26",
      "DOI": "10.1093/jla/laae003",
      "url": "https://academic.oup.com/jla/article/16/1/64/7699227",
      "id": "plan-source-3",
      "attachments": [],
      "tags": [
        {
          "tag": "AI Outcomes"
        },
        {
          "tag": "planning-document-v0.2"
        }
      ]
    },
    {
      "itemType": "report",
      "title": "Formal Opinion 512: Generative Artificial Intelligence Tools",
      "creators": [
        {
          "creatorType": "author",
          "lastName": "ABA Standing Committee on Ethics and Professional Responsibility",
          "fieldMode": 1
        }
      ],
      "institution": "American Bar Association",
      "reportNumber": "512",
      "date": "2024-07-29",
      "url": "https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf",
      "id": "plan-source-4",
      "attachments": [],
      "tags": [
        {
          "tag": "AI Outcomes"
        },
        {
          "tag": "planning-document-v0.2"
        }
      ]
    },
    {
      "itemType": "webpage",
      "title": "AI Outcomes Research Brief",
      "creators": [
        {
          "creatorType": "author",
          "firstName": "Michael",
          "lastName": "Kanter"
        }
      ],
      "websiteTitle": "GitBook project documentation",
      "date": "2026-10-15",
      "url": "https://mk-hls.gitbook.io/mk-hls-docs/process/methods/project-brief",
      "extra": "Version 0.1. Consulted repository-backed docs/project-brief.md at commit 706ddd8. Live rendered-page access unverified.",
      "id": "plan-source-5",
      "attachments": [],
      "tags": [
        {
          "tag": "AI Outcomes"
        },
        {
          "tag": "planning-document-v0.2"
        }
      ]
    },
    {
      "itemType": "webpage",
      "title": "Legal Profession Scenario Research Method",
      "creators": [
        {
          "creatorType": "author",
          "firstName": "Michael",
          "lastName": "Kanter"
        }
      ],
      "websiteTitle": "GitBook project documentation",
      "date": "2026-10-15",
      "url": "https://mk-hls.gitbook.io/mk-hls-docs/process/methods/legal-research-method",
      "extra": "Version 0.1. Consulted repository-backed docs/legal-research-method.md at commit 706ddd8. Live rendered-page access unverified.",
      "id": "plan-source-6",
      "attachments": [],
      "tags": [
        {
          "tag": "AI Outcomes"
        },
        {
          "tag": "planning-document-v0.2"
        }
      ]
    }
  ],
  "uri": "https://mk-hls.gitbook.io/mk-hls-docs"
}
````

### tmp/pdfs/zotero-plan-receipt.json

SHA-256: a294c5dee8f8fafddcba931a86e4e72e33e1472d88f054e76b4a429f74c4a019

````text
{
  "newItems": 6,
  "alreadyPresent": 0,
  "destination": "My Library",
  "tags": [
    "AI Outcomes",
    "planning-document-v0.2"
  ],
  "responses": [
    {
      "status": 201,
      "body": ""
    },
    {
      "status": 200,
      "body": "{}"
    }
  ],
  "verifiedItems": [
    {
      "title": "Lawyering in the Age of Artificial Intelligence",
      "key": "5WC4CURT",
      "libraryID": 1,
      "url": "https://scholarship.law.umn.edu/minnlrev/vol109/iss1/3/"
    },
    {
      "title": "AI-Powered Lawyering: AI Reasoning Models, Retrieval Augmented Generation, and the Future of Legal Practice",
      "key": "7HRJRYTT",
      "libraryID": 1,
      "url": "https://scholarship.law.umn.edu/faculty_articles/1207/"
    },
    {
      "title": "Large Legal Fictions: Profiling Legal Hallucinations in Large Language Models",
      "key": "A3HGEMAB",
      "libraryID": 1,
      "url": "https://academic.oup.com/jla/article/16/1/64/7699227"
    },
    {
      "title": "Formal Opinion 512: Generative Artificial Intelligence Tools",
      "key": "EQL8V8WB",
      "libraryID": 1,
      "url": "https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-512.pdf"
    },
    {
      "title": "AI Outcomes Research Brief",
      "key": "XYIZFHZ3",
      "libraryID": 1,
      "url": "https://mk-hls.gitbook.io/mk-hls-docs/process/methods/project-brief"
    },
    {
      "title": "Legal Profession Scenario Research Method",
      "key": "AG827LET",
      "libraryID": 1,
      "url": "https://mk-hls.gitbook.io/mk-hls-docs/process/methods/legal-research-method"
    }
  ],
  "verification": "Read-only database copies including WAL; six unique live item titles verified after connector save. No direct writes to database. Cloud sync not verified."
}
````

### writing/SUMMARY.md

SHA-256: 7cdfe7a3a90d14f90e901b7cb109f6023fcec60580175b5ec229de81835fa8b7

````text
# Table of contents

* [Plans, drafts and revisions](README.md)
* [AI Outcomes project plan v0.1](planning-document-2026-10-15-v0.1.md)
* [AI Outcomes project plan v0.2 with GitBook references](planning-document-2026-10-15-v0.2.md)

````

### process/SUMMARY.md

SHA-256: 36cdc9738efd5f759c302d45fbf06ef60ffb26fddb78494fb080cb05c3798b3d

````text
# Table of contents

* [Word planning document and Zotero import](revision-2026-10-15-planning-word-zotero.md)

* [AI Outcomes planning document v0.1](revision-2026-10-15-planning-document.md)

* [Process records](README.md)
* [Secure launch computer-setup session prompt](setup-2026-10-15-secure-launch-session-prompt.md)
  * [Exact reusable prompt](setup-2026-10-15-secure-launch-session-prompt/prompt-v0.1.txt)
  * [Exact navigation change](setup-2026-10-15-secure-launch-session-prompt/navigation-v0.1.json)
  * [Destination receipt](setup-2026-10-15-secure-launch-session-prompt-receipt.md)
* [OAuth launch routes and sandbox requirements](setup-2026-10-15-oauth-chamber-launch.md)
  * [Exact inputs and plan archive](setup-2026-10-15-oauth-chamber-launch/archive-v0.1.md)
  * [Destination receipt](setup-2026-10-15-oauth-chamber-launch-receipt.md)
* [AI Outcomes research direction and safeguards](revision-2026-10-15-proposal-alignment.md)
  * [Destination receipt](revision-2026-10-15-proposal-alignment-receipt.md)
  * [Exact artifact archive](revision-2026-10-15-proposal-alignment/archive-index-v0.1.md)
    * [Exact archive part 1](revision-2026-10-15-proposal-alignment/archive-part1-v0.1.md)
    * [Exact archive part 2](revision-2026-10-15-proposal-alignment/archive-part2-v0.1.md)
    * [Exact archive part 3](revision-2026-10-15-proposal-alignment/archive-part3-v0.1.md)
    * [Exact archive part 4](revision-2026-10-15-proposal-alignment/archive-part4-v0.1.md)
* [MAIN_Chamber infrastructure, verification and roster adoption](chamber00.md)
  * [Publication and filing receipt](chamber00-receipt.md)
  * [Runtime invocation and blockers](https://github.com/mkant18/ai-class-persona-project/blob/main/docs/chamber-runtime.md)
  * [Michael's exact roster adoption](https://github.com/mkant18/ai-class-persona-project/blob/main/personas/roster-adoption-2026-10-15.md)
  * [Roster proposal](chamber00/roster-proposal-v0.1.md)
  * [Final integration and current checks](chamber00/integration-final-v0.1.md)
  * [Adversarial evidence and limits](chamber00/adversarial-scope-v0.1.md)
  * [Exact archive index](chamber00/archive-index-v0.1.md)
  * [Exact archive part 1](chamber00/archive-part1-v0.1.md)
  * [Exact archive part 2](chamber00/archive-part2-v0.1.md)
  * [Exact archive part 3](chamber00/archive-part3-v0.1.md)
  * [Exact archive part 4](chamber00/archive-part4-v0.1.md)
  * [Exact archive part 5](chamber00/archive-part5-v0.1.md)
  * [Exact archive part 6](chamber00/archive-part6-v0.1.md)
  * [Exact archive part 7](chamber00/archive-part7-v0.1.md)
  * [Exact archive part 8](chamber00/archive-part8-v0.1.md)
  * [Exact archive part 9](chamber00/archive-part9-v0.1.md)
  * [Exact archive part 10](chamber00/archive-part10-v0.1.md)
* [Merge all project work into main and verify GitBook](revision-2026-10-15-main-gitbook-sync.md)
  * [Publication and verification receipt](revision-2026-10-15-main-gitbook-sync-receipt.md)
  * [Exact publication archive part 1](revision-2026-10-15-main-gitbook-sync/archive-part1-v0.1.md)
  * [Exact publication archive part 2](revision-2026-10-15-main-gitbook-sync/archive-part2-v0.1.md)
  * [Exact publication archive part 3](revision-2026-10-15-main-gitbook-sync/archive-part3-v0.1.md)
  * [Exact publication archive part 4](revision-2026-10-15-main-gitbook-sync/archive-part4-v0.1.md)
  * [Exact publication archive part 5](revision-2026-10-15-main-gitbook-sync/archive-part5-v0.1.md)
  * [Exact publication archive part 6](revision-2026-10-15-main-gitbook-sync/archive-part6-v0.1.md)
  * [Final publication navigation](revision-2026-10-15-main-gitbook-sync/publication-navigation-v0.2.md)
* [Michael confirmed sole authorship](revision-2026-10-15-sole-authorship.md)
* [GitBook readability and persona navigation](revision-2026-10-14-gitbook-readability.md)
  * [Exact before/after archive](revision-2026-10-14-gitbook-readability/artifacts-v0.1.md)
  * [Publication and filing receipt](revision-2026-10-14-gitbook-readability-receipt.md)
* [Secure execution implementation handoff](setup-2026-10-14-secure-execution-handoff.md)
* [Chamber series setup and broker verification](setup-2026-10-14-chamber-series.md)
  * [Exact setup artifacts](setup-2026-10-14-chamber-series/artifacts-v0.1.md)
  * [Independent filing receipt](setup-2026-10-14-chamber-series-receipt.md)
* [GitBook primary metadata and recurring freshness](revision-2026-10-14-gitbook-primary.md)
* [Repository adoption](setup-2026-10-14-repository-adoption.md)
* [Persona intake revision](revision-2026-10-14-persona-intake.md)
* [Default Notion and GitBook filing](revision-2026-10-14-dual-process-filing.md)
* [Roberts / Dragonfly AI narratives source intake](source-intake-2026-10-14-roberts-dragonfly-ai.md)
* [Nine proposed composite personas](revision-2026-10-14-nine-composite-personas/README.md)
  * [Review roster](revision-2026-10-14-nine-composite-personas/roster-v0.1.md)
  * [Work and geopolitics exact archive](revision-2026-10-14-nine-composite-personas/archive-work_power-v0.1.md)
  * [Institutions and truth exact archive](revision-2026-10-14-nine-composite-personas/archive-institutions_truth-v0.1.md)
  * [Environment, safety and human agency exact archive](revision-2026-10-14-nine-composite-personas/archive-planet_human_safety-v0.1.md)
  * [Intake, audit and review plan exact archive](revision-2026-10-14-nine-composite-personas/archive-common-v0.1.md)
  * [Confirmed filing receipt](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-receipt.md)
  * [Whitespace check clarification](revision-2026-10-14-nine-composite-personas/revision-2026-10-14-nine-composite-personas-whitespace-receipt.md)
* [Four candidate overlooked lenses](revision-2026-10-14-missed-lenses/README.md)
  * [Candidate review overview](revision-2026-10-14-missed-lenses/overview-v0.1.md)
  * [Exact prompt and research archive](revision-2026-10-14-missed-lenses/archive-v0.1.md)
  * [Filing receipt and Michael's later feedback](revision-2026-10-14-missed-lenses/revision-2026-10-14-missed-lenses-receipt.md)
* [Twelve further lens alternatives and diagnostic prompt](revision-2026-10-14-more-missed-lenses/README.md)
  * [Candidate overview](revision-2026-10-14-more-missed-lenses/overview-v0.1.md)
  * [Exact research and new-session prompts](revision-2026-10-14-more-missed-lenses/archive-v0.1.md)
* [Deep persona and group library](revision-2026-10-14-persona-library.md)
* [GitBook persona-library YAML mapping](revision-2026-10-14-gitbook-persona-mapping.md)

* [Round03 — independent missing-lenses diagnostic](round03.md)
  * [Candidate map and Michael interview questions](round03/candidate-map-v0.1.md)
  * [Exact inputs, outputs and verification](round03/README.md)
  * [Verified Notion and repository publication receipt](round03-receipt.md)
* [Tool-agnostic execution work plan](revision-2026-10-14-tool-agnostic.md)

* [Historical Notion import access limitation](setup-2026-10-14-notion-import-access-blocked.md)

* [Codex/ChatGPT and Pi runtime setup](setup-2026-10-15-secure-runtime.md)
  * [Exact runtime archive](setup-2026-10-15-secure-runtime/archive/index.md)
  * [Publication and live-rendering receipt](setup-2026-10-15-secure-runtime-receipt.md)

* [ChatGPT gateway completion validation](revision-2026-10-15-chatgpt-workability.md)
  * [Filing receipt](revision-2026-10-15-chatgpt-workability-receipt.md)
* [ChatGPT launcher acceptance test](verification-2026-10-15-chatgpt-launch.md)

````

### .gitattributes

SHA-256: e0fa1aee4c12b86a2518a3084bc184f4b1d8cd5f3fb8a2bbd87e10e089299417

````text
output/pdf/ai-outcomes-planning-document-v0.1.pdf -text
output/docx/ai-outcomes-planning-document-v0.2.docx -text

````

DOCX binary: output/docx/ai-outcomes-planning-document-v0.2.docx

SHA-256: c725179a5f03bc3ffe6a9982b2a566350ca34876a0e80881a29e785c131c8e06
