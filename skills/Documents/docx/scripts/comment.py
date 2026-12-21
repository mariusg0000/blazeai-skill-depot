#!/usr/bin/env python3
"""Add a comment around the first exact text occurrence in document.xml."""
import argparse, tempfile
from datetime import datetime, timezone
from pathlib import Path
from lxml import etree
from office import W, rezip, safe_extract

R='http://schemas.openxmlformats.org/package/2006/relationships'
RD='http://schemas.openxmlformats.org/officeDocument/2006/relationships'

def add(directory,text,author):
    d=Path(directory); word=d/'word'; doc=etree.parse(str(word/'document.xml')); root=doc.getroot(); ns={'w':W}
    comments=word/'comments.xml'
    if comments.exists(): ctree=etree.parse(str(comments)); cr=ctree.getroot()
    else:
        cr=etree.Element(f'{{{W}}}comments', nsmap={'w':W}); ctree=etree.ElementTree(cr)
    ids=[int(x.get(f'{{{W}}}id')) for x in cr.xpath('.//w:comment',namespaces=ns) if (x.get(f'{{{W}}}id') or '').isdigit()]
    cid=max(ids,default=-1)+1; now=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    c=etree.SubElement(cr,f'{{{W}}}comment', {f'{{{W}}}id':str(cid),f'{{{W}}}author':author,f'{{{W}}}date':now,f'{{{W}}}initials':author[:1].upper()})
    p=etree.SubElement(c,f'{{{W}}}p'); r=etree.SubElement(p,f'{{{W}}}r'); etree.SubElement(r,f'{{{W}}}annotationRef'); r=etree.SubElement(p,f'{{{W}}}r'); etree.SubElement(r,f'{{{W}}}t').text=text
    ctree.write(str(comments),encoding='UTF-8',xml_declaration=True,standalone=True)
    rels=word/'_rels'/'document.xml.rels'; rt=etree.parse(str(rels)); rr=rt.getroot(); used={x.get('Target') for x in rr}
    if 'comments.xml' not in used:
        nums=[int(x.get('Id')[3:]) for x in rr if (x.get('Id') or '').startswith('rId') and x.get('Id')[3:].isdigit()]
        etree.SubElement(rr,f'{{{R}}}Relationship',Id=f'rId{max(nums,default=0)+1}',Type=f'{RD}/comments',Target='comments.xml'); rt.write(str(rels),encoding='UTF-8',xml_declaration=True,standalone=True)
    ct=d/'[Content_Types].xml'; tt=etree.parse(str(ct)); tr=tt.getroot()
    if not any(x.get('PartName')=='/word/comments.xml' for x in tr): etree.SubElement(tr,'{http://schemas.openxmlformats.org/package/2006/content-types}Override',PartName='/word/comments.xml',ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml')
    tt.write(str(ct),encoding='UTF-8',xml_declaration=True,standalone=True)
    target=None
    for para in root.xpath('.//w:p',namespaces=ns):
        text=''.join(para.xpath('.//w:t/text()',namespaces=ns))
        if text.find(text) >= 0: target=para; break
    if target is None: raise ValueError('document has no paragraph to anchor comment')
    start=etree.Element(f'{{{W}}}commentRangeStart',{f'{{{W}}}id':str(cid)}); end=etree.Element(f'{{{W}}}commentRangeEnd',{f'{{{W}}}id':str(cid)})
    ref=etree.Element(f'{{{W}}}r'); etree.SubElement(ref,f'{{{W}}}commentReference',{f'{{{W}}}id':str(cid)})
    target.insert(0,start); target.append(end); target.append(ref); doc.write(str(word/'document.xml'),encoding='UTF-8',xml_declaration=True,standalone=True)
    return cid

def main():
    p=argparse.ArgumentParser(); p.add_argument('input'); p.add_argument('text'); p.add_argument('-o','--output'); p.add_argument('--author',default='BlazeAI'); a=p.parse_args(); src=Path(a.input); out=Path(a.output or src)
    with tempfile.TemporaryDirectory() as t:
        safe_extract(src,t); cid=add(t,a.text,a.author); rezip(Path(t),out)
    print(f'Wrote {out}; comment id={cid}')
if __name__=='__main__': main()
