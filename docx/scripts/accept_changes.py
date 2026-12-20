#!/usr/bin/env python3
"""Accept Word insertions and remove Word deletions in document.xml."""
import argparse, tempfile
from pathlib import Path
from lxml import etree
from office import W, rezip, safe_extract

def accept(directory):
    path=Path(directory)/'word'/'document.xml'; tree=etree.parse(str(path)); root=tree.getroot()
    ns={'w':W}
    for deleted in root.xpath('.//w:del', namespaces=ns):
        parent=deleted.getparent()
        if parent is not None: parent.remove(deleted)
    for inserted in root.xpath('.//w:ins', namespaces=ns):
        parent=inserted.getparent(); pos=parent.index(inserted)
        for child in list(inserted):
            parent.insert(pos, child); pos += 1
        parent.remove(inserted)
    tree.write(str(path), encoding='UTF-8', xml_declaration=True, standalone=True)

def main():
    p=argparse.ArgumentParser(); p.add_argument('input'); p.add_argument('output'); a=p.parse_args()
    src=Path(a.input); out=Path(a.output)
    with tempfile.TemporaryDirectory() as t:
        safe_extract(src,t); accept(t); rezip(Path(t),out)
    print(f'Wrote {out}')
if __name__=='__main__': main()
