#!/usr/bin/env python3
"""Basic safety and OOXML consistency checks for DOCX/DOTX."""
import argparse, tempfile, zipfile
from pathlib import Path
from lxml import etree
from office import W, safe_extract

def validate(src):
    errors=[]
    with tempfile.TemporaryDirectory() as t:
        try: safe_extract(src,t)
        except Exception as e: return [str(e)]
        d=Path(t); required=['[Content_Types].xml','word/document.xml']
        errors += [f'missing {x}' for x in required if not (d/x).exists()]
        try: root=etree.parse(str(d/'word/document.xml')).getroot()
        except Exception as e: return errors+[f'invalid document.xml: {e}']
        ns={'w':W}
        for x in root.xpath('.//w:del//w:t',namespaces=ns): errors.append('w:t inside w:del; use w:delText')
        starts={x.get(f'{{{W}}}id') for x in root.xpath('.//w:commentRangeStart',namespaces=ns)}
        ends={x.get(f'{{{W}}}id') for x in root.xpath('.//w:commentRangeEnd',namespaces=ns)}
        if starts != ends: errors.append('comment range markers are not paired')
        for x in root.xpath('.//w:t',namespaces=ns):
            text=x.text or ''
            if text[:1].isspace() or text[-1:].isspace():
                if x.get('{http://www.w3.org/XML/1998/namespace}space') != 'preserve': errors.append('text whitespace missing xml:space="preserve"')
    return errors

def main():
    p=argparse.ArgumentParser(); p.add_argument('input'); a=p.parse_args(); errors=validate(Path(a.input))
    if errors:
        print('FAILED'); print('\n'.join(f'- {e}' for e in errors)); raise SystemExit(1)
    print('PASSED')
if __name__=='__main__': main()
