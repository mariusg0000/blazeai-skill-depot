#!/usr/bin/env python3
"""Merge adjacent identically formatted Word runs."""
import argparse, shutil, tempfile
from pathlib import Path
from lxml import etree
from office import W, rezip, safe_extract

def process(directory):
    path = Path(directory) / 'word' / 'document.xml'
    tree = etree.parse(str(path)); root = tree.getroot()
    for e in root.xpath('.//w:proofErr', namespaces={'w': W}): e.getparent().remove(e)
    count = 0
    for parent in root.xpath('.//w:p | .//w:ins | .//w:del', namespaces={'w': W}):
        children = list(parent)
        i = 0
        while i + 1 < len(children):
            a, b = children[i], children[i+1]
            if a.tag == b.tag == f'{{{W}}}r':
                ar, br = a.find(f'{{{W}}}rPr'), b.find(f'{{{W}}}rPr')
                if etree.tostring(ar) == etree.tostring(br):
                    for child in list(b):
                        if child.tag != f'{{{W}}}rPr': a.append(child)
                    parent.remove(b); children.pop(i+1); count += 1; continue
            i += 1
    tree.write(str(path), encoding='UTF-8', xml_declaration=True, standalone=True)
    return count

def main():
    p=argparse.ArgumentParser(); p.add_argument('input'); p.add_argument('-o','--output'); a=p.parse_args()
    src=Path(a.input)
    if src.is_dir(): print(f'Merged {process(src)} runs')
    elif src.suffix.lower() in ('.docx','.dotx'):
        with tempfile.TemporaryDirectory() as t:
            safe_extract(src,t); n=process(t); out=Path(a.output or src); rezip(Path(t),out); print(f'Merged {n} runs; wrote {out}')
    else: p.error('input must be an unpacked directory or DOCX/DOTX')
if __name__=='__main__': main()
