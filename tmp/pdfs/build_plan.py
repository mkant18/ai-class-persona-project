from pathlib import Path
from xml.sax.saxutils import escape
import re
from reportlab.platypus import SimpleDocTemplate, Paragraph, PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from pypdf import PdfReader
import pypdfium2 as pdfium

root = Path('M:/Coding_Projects/ai_ap_outcomes')
source = root / 'writing/planning-document-2026-10-15-v0.1.md'
out = root / 'output/pdf/ai-outcomes-planning-document-v0.1.pdf'
styles = {
 'title': ParagraphStyle('title', fontName='Times-Bold',fontSize=17,leading=20,spaceAfter=12),
 'meta': ParagraphStyle('meta',fontName='Times-Roman',fontSize=10,leading=12,spaceAfter=16),
 'body': ParagraphStyle('body',fontName='Times-Roman',fontSize=11.5,leading=15.5,spaceAfter=11),
 'head': ParagraphStyle('head',fontName='Times-Bold',fontSize=12,leading=15,spaceBefore=6,spaceAfter=8),
 'ref': ParagraphStyle('ref',fontName='Times-Roman',fontSize=9,leading=11,spaceAfter=7),
}
story=[]
for i, block in enumerate(source.read_text(encoding='utf-8').strip().split('\n\n')):
 if block == '<!-- pagebreak -->':
  story.append(PageBreak()); continue
 kind = 'title' if block.startswith('# ') else 'head' if block.startswith('## ') else 'meta' if i == 1 else 'ref' if re.match(r'^\[\d\]', block) else 'body'
 text = escape(re.sub(r'^#{1,2} ', '', block))
 text = re.sub(r'\*([^*]+)\*',r'<i>\1</i>',text)
 text = re.sub(r'(https://\S+)',r'<link href="\1" color="#243c65">\1</link>',text)
 story.append(Paragraph(text,styles[kind]))
def footer(canvas,doc):
 canvas.setFont('Times-Roman',9)
 canvas.drawString(62,35,'Michael Kanter | Project plan | Draft v0.1')
 canvas.drawRightString(550,35,str(doc.page))
SimpleDocTemplate(str(out),pagesize=(612,792),leftMargin=62,rightMargin=62,topMargin=49,bottomMargin=52,title='AI Outcomes and Plausible Futures for the Legal Profession',author='Michael Kanter').build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(out)
assert len(reader.pages)==3, f'Expected 3 pages; got {len(reader.pages)}'
doc=pdfium.PdfDocument(str(out))
for i,page in enumerate(doc):
 page.render(scale=1.25).to_pil().save(root/f'tmp/pdfs/page-{i+1}.png')
print(f'PDF: {len(reader.pages)} pages; markdown: {len(source.read_text(encoding="utf-8").split())} words')
