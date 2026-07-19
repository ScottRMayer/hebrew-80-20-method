#!/usr/bin/env python3
"""Assemble sections/*.html (sorted) into one PDF via WeasyPrint."""
import glob, os, sys
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

HERE = os.path.dirname(os.path.abspath(__file__))
SECT = os.path.join(HERE, "sections")
CSSF = os.path.join(HERE, "style.css")

def main(out):
    files = sorted(glob.glob(os.path.join(SECT, "*.html")))
    if not files:
        print("no section files"); sys.exit(1)
    parts = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            parts.append(f"<!-- {os.path.basename(f)} -->\n" + fh.read())
    body = "\n".join(parts)
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The 80/20 Hebrew Method</title></head><body>{body}</body></html>"""
    fc = FontConfiguration()
    HTML(string=doc, base_url=HERE).write_pdf(out, stylesheets=[CSS(CSSF, font_config=fc)], font_config=fc)
    print("wrote", out, os.path.getsize(out), "bytes")
    print("sections:", len(files))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out.pdf")
    main(out)
