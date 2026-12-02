#!/usr/bin/env python3
"""Copy the page images out of a scanned PDF, with no PDF library.

usage: python3 -I pdf_pages.py <scan.pdf> <outdir> [first-last]
Archive scans (for example the Ukrainian metric books and revision lists on Wikimedia Commons) are often
one JPEG per page, and can be several GB. This writes outdir/0001.jpg, 0002.jpg ... in file order, so you
can read only the pages you need. Shrink a page before reading it: sips -Z 1800 in.jpg --out small.jpg
(macOS) or convert in.jpg -resize 1800x1800 small.jpg (ImageMagick).
Only JPEG (DCTDecode) pages are found; for JPEG 2000 (JPXDecode) scans use pdfimages or PyMuPDF instead.
The PDF is untrusted: run with python3 -I and write to a new, empty folder.
"""
import mmap, os, sys


def pages(pdf, out, lo=1, hi=10**9):
    os.makedirs(out, exist_ok=True)
    n = pos = 0
    with open(pdf, 'rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as m:
        while True:
            i = m.find(b'/DCTDecode', pos)
            if i < 0:
                break
            s = m.find(b'stream', i) + 6
            while m[s:s + 1] in (b'\r', b'\n'):
                s += 1
            e = m.find(b'endstream', s)
            if e < 0:
                break
            pos = e
            n += 1
            if n < lo:
                continue
            if n > hi:
                break
            data = m[s:e].rstrip(b'\r\n')
            if data[:2] != b'\xff\xd8':
                print('page %d: not a plain JPEG, skipped' % n)
                continue
            with open(os.path.join(out, '%04d.jpg' % n), 'wb') as w:
                w.write(data)
    return n


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    lo, hi = map(int, sys.argv[3].split('-')) if len(sys.argv) > 3 else (1, 10**9)
    print('images seen:', pages(sys.argv[1], sys.argv[2], lo, hi))
