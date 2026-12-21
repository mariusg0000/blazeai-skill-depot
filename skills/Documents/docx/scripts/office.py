"""Safe OOXML package helpers."""
from pathlib import Path
import os, stat, tempfile, zipfile
from lxml import etree

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS = {'w': W}

def safe_extract(src, dest):
    dest = Path(dest).resolve()
    with zipfile.ZipFile(src) as z:
        for info in z.infolist():
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError(f'symlink archive entry: {info.filename}')
            target = (dest / info.filename).resolve()
            if not target.is_relative_to(dest):
                raise ValueError(f'unsafe archive entry: {info.filename}')
            z.extract(info, dest)

def rezip(src_dir, output):
    src_dir, output = Path(src_dir), Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=output.parent, suffix='.tmp')
    try:
        with os.fdopen(fd, 'wb') as fh, zipfile.ZipFile(fh, 'w', zipfile.ZIP_DEFLATED) as z:
            files = sorted(p for p in src_dir.rglob('*') if p.is_file())
            ct = src_dir / '[Content_Types].xml'
            if ct in files:
                z.write(ct, '[Content_Types].xml', compress_type=zipfile.ZIP_STORED)
                files.remove(ct)
            for p in files:
                z.write(p, p.relative_to(src_dir).as_posix())
        os.replace(tmp, output)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def parse(path):
    return etree.parse(str(path), etree.XMLParser(remove_blank_text=False))

def write(tree, path):
    tree.write(str(path), encoding='UTF-8', xml_declaration=True, standalone=True)

def unpack_docx(src, dest):
    Path(dest).mkdir(parents=True, exist_ok=True)
    safe_extract(src, dest)
