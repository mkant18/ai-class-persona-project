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
