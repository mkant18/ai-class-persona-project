// build-docx-assembled.js: copy of step0/scripts-used/build-docx.js with (1) per-scenario footnote-id prefixes (s1_..s3_) accepted in 'note N' remapping and (2) a page break before each level-1 heading. Usage: NODE_PATH=<dir with docx> node build-docx-assembled.js IN.md OUT.docx

const fs=require('fs');
const d=require('docx');
const {Document,Packer,Paragraph,TextRun,HeadingLevel,Table,TableRow,TableCell,WidthType,FootnoteReferenceRun,ExternalHyperlink,AlignmentType,BorderStyle,LevelFormat}=d;
const [,, inp, out]=process.argv;
const md=fs.readFileSync(inp,'utf8').split('\n');
// collect footnote defs
const defs={}; const body=[];
for(const l of md){ const m=l.match(/^\[\^([^\]]+)\]:\s*(.*)$/); if(m) defs[m[1]]=m[2]; else body.push(l); }
// order of first reference in body (excluding appendix Notes which are only defs)
const order=[]; const seen=new Set();
for(const l of body){ for(const m of l.matchAll(/\[\^([^\]]+)\]/g)){ if(!seen.has(m[1])){seen.add(m[1]); order.push(m[1]);} } }
const missing=Object.keys(defs).filter(k=>!seen.has(k)); const undef=order.filter(k=>!(k in defs));
const seq={}; order.forEach((k,i)=>seq[k]=i+1);
const TOK='(?:s\\d_)?b?\\d+';
function remap(s){ return s.replace(new RegExp('\\b(notes?) ('+TOK+'(?:(?:–|, | and | to )'+TOK+')*)','g'),(all,w,list)=>w+' '+list.replace(new RegExp(TOK,'g'),t=>seq[t]!==undefined?String(seq[t]):t)); }
const FONT='Times New Roman';
function runs(text,opt={}){
  const out=[]; const re=/(\[\^[^\]]+\])|(\*\*[^*]+\*\*)|(\*[^*]+\*)|(\x60[^\x60]+\x60)|(<https?:[^>]+>)/g;
  let last=0,m; text=text;
  while((m=re.exec(text))){
    if(m.index>last) out.push(new TextRun({text:text.slice(last,m.index),font:FONT,size:opt.size,...opt.r}));
    const t=m[0];
    if(t.startsWith('[^')) out.push(new FootnoteReferenceRun(seq[t.slice(2,-1)]));
    else if(t.startsWith('**')) out.push(new TextRun({text:t.slice(2,-2),bold:true,font:FONT,size:opt.size}));
    else if(t.startsWith('*')) out.push(new TextRun({text:t.slice(1,-1),italics:true,font:FONT,size:opt.size}));
    else if(t.startsWith('\x60')) out.push(new TextRun({text:t.slice(1,-1),font:'Courier New',size:(opt.size||22)-2}));
    else { const u=t.slice(1,-1); out.push(new ExternalHyperlink({link:u,children:[new TextRun({text:u,style:'Hyperlink',font:FONT,size:opt.size})]})); }
    last=m.index+t.length;
  }
  if(last<text.length) out.push(new TextRun({text:text.slice(last),font:FONT,size:opt.size,...opt.r}));
  return out;
}
const kids=[]; let i=0;
const bd={style:BorderStyle.SINGLE,size:4,color:'999999'}; const borders={top:bd,bottom:bd,left:bd,right:bd};
while(i<body.length){
  const l=remap(body[i]);
  if(l.trim()===''){i++;continue;}
  if(l.startsWith('|')){
    const rows=[]; while(i<body.length&&body[i].startsWith('|')){ rows.push(remap(body[i])); i++; }
    const cells=rows.filter(r=>!/^\|[-| ]+\|$/.test(r)).map(r=>r.replace(/^\||\|$/g,'').split(/(?<!\\)\|/).map(c=>c.trim()));
    const n=cells[0].length; const total=9360; const w=Math.floor(total/n);
    kids.push(new Table({width:{size:total,type:WidthType.DXA},columnWidths:Array(n).fill(w),rows:cells.map((r,ri)=>new TableRow({tableHeader:ri===0,children:r.map(c=>new TableCell({borders,width:{size:w,type:WidthType.DXA},margins:{top:40,bottom:40,left:80,right:80},children:[new Paragraph({children:runs(c,{size:17,r:ri===0?{bold:true}:{}})})]}))}))}));
    kids.push(new Paragraph({children:[]})); continue;
  }
  if(l.startsWith('### ')) {kids.push(new Paragraph({heading:HeadingLevel.HEADING_3,children:[new TextRun({text:l.slice(4),font:FONT,bold:true})]}));i++;continue;}
  if(l.startsWith('## ')) {kids.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:[new TextRun({text:l.slice(3),font:FONT,bold:true})]}));i++;continue;}
  if(l.startsWith('# ')) {kids.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:kids.length>0,children:[new TextRun({text:l.slice(2),font:FONT,bold:true})]}));i++;continue;}
  if(/^---+$/.test(l.trim())){kids.push(new Paragraph({border:{bottom:{style:BorderStyle.SINGLE,size:6,color:'999999',space:1}},children:[]}));i++;continue;}
  if(l.startsWith('- ')){kids.push(new Paragraph({numbering:{reference:'bul',level:0},children:runs(l.slice(2),{size:22})}));i++;continue;}
  kids.push(new Paragraph({spacing:{after:120},children:runs(l,{size:22})})); i++;
}
const footnotes={}; order.forEach(k=>{ if(defs[k]!==undefined) footnotes[seq[k]]={children:[new Paragraph({children:runs(remap(defs[k]),{size:18})})]}; });
const doc=new Document({
  styles:{default:{document:{run:{font:FONT,size:22}}},paragraphStyles:[
   {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{size:32,bold:true,font:FONT},paragraph:{spacing:{before:240,after:160},outlineLevel:0}},
   {id:'Heading2',name:'Heading 2',basedOn:'Normal',next:'Normal',quickFormat:true,run:{size:28,bold:true,font:FONT},paragraph:{spacing:{before:240,after:120},outlineLevel:1}},
   {id:'Heading3',name:'Heading 3',basedOn:'Normal',next:'Normal',quickFormat:true,run:{size:24,bold:true,font:FONT},paragraph:{spacing:{before:200,after:100},outlineLevel:2}}]},
  numbering:{config:[{reference:'bul',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:720,hanging:360}}}}]}]},
  footnotes,
  sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:1440,right:1440,bottom:1440,left:1440}}},children:kids}]
});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync(out,b); console.log(JSON.stringify({footnotes:order.length,missingRefs:missing,undefined:undef,map:Object.fromEntries(order.map(k=>[k,seq[k]]))}));});
