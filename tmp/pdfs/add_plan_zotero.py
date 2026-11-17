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
