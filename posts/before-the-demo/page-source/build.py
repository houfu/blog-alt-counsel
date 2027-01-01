"""Builds ../before-the-demo-page.pdf (fillable A4) and a PNG preview from page.html."""
import json, subprocess, pathlib
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, DictionaryObject, FloatObject, NameObject,
    NumberObject, StreamObject, TextStringObject)
H=pathlib.Path(__file__).resolve().parent; OUT=H.parent/'before-the-demo-page.pdf'
js="""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
await p.goto('file://%s/page.html');await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>({main:document.querySelector('main').getBoundingClientRect().bottom,stub:document.querySelector('.stub').getBoundingClientRect().top,f:[...document.querySelectorAll('[data-n]')].map(e=>{const r=e.getBoundingClientRect();return {n:e.dataset.n,big:!!e.dataset.big,x:r.x,y:r.y,w:r.width,h:r.height}})}));
await p.pdf({path:'/tmp/bg.pdf',preferCSSPageSize:true,printBackground:true});console.log(JSON.stringify(r));await b.close()})()"""%H
d=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True,check=True).stdout)
print('gap above stub px',d['stub']-d['main'],'fields',len(d['f']))
bg=PdfReader('/tmp/bg.pdf'); assert len(bg.pages)==1; pg=bg.pages[0]; W,Ht=float(pg.mediabox.width),float(pg.mediabox.height); k=.75
w=PdfWriter(clone_from=bg); page=w.pages[0]
N,T,A,D=NameObject,TextStringObject,ArrayObject,DictionaryObject
font=lambda n:w._add_object(D({N('/Type'):N('/Font'),N('/Subtype'):N('/Type1'),N('/BaseFont'):N(n),N('/Encoding'):N('/WinAnsiEncoding')}))
dr=D({N('/Font'):D({N('/Helv'):font('/Helvetica'),N('/HeBo'):font('/Helvetica-Bold')})})
fields=A()
for f in d['f']:
    x0,y1=f['x']*k+1,Ht-f['y']*k; x1,y0=x0+f['w']*k-2,y1-f['h']*k
    form=StreamObject(); form.update({N('/Type'):N('/XObject'),N('/Subtype'):N('/Form'),N('/BBox'):A([FloatObject(v) for v in (0,0,x1-x0,y1-y0)]),N('/Resources'):dr}); form._data=b'/Tx BMC EMC'
    o=w._add_object(D({N('/Type'):N('/Annot'),N('/Subtype'):N('/Widget'),N('/FT'):N('/Tx'),N('/T'):T(f['n']),N('/TU'):T(f['n'].replace('_',' ')),N('/V'):T(''),
      N('/Rect'):A([FloatObject(round(v,2)) for v in (x0,y0,x1,y1)]),N('/F'):NumberObject(4),N('/Ff'):NumberObject(0 if f['big'] else 4096),
      N('/DA'):T('/HeBo 18 Tf 0.106 0.07 0.063 rg' if f['big'] else '/Helv 7.5 Tf 0.106 0.07 0.063 rg'),N('/P'):page.indirect_reference,N('/AP'):D({N('/N'):w._add_object(form)})}))
    fields.append(o)
page[N('/Annots')]=A(fields)
w._root_object[N('/AcroForm')]=w._add_object(D({N('/Fields'):fields,N('/DR'):dr,N('/DA'):T('/Helv 7.5 Tf 0 g'),N('/NeedAppearances'):BooleanObject(True)}))
w.add_metadata({'/Title':'Before the demo','/Author':'alt-counsel.com'}); w.write(OUT)
subprocess.run(['pdftoppm','-r','150','-png','-singlefile',OUT,H.parent/'before-the-demo-page'],check=True,stderr=subprocess.DEVNULL)
print(OUT.stat().st_size,'bytes, fields',len(PdfReader(OUT).get_fields()),'page',W,Ht)
