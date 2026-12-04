"""Export a lecture deck (built by gen.py) to a PDF.

Usage: python3 export.py A out.pdf   (or B)
Needs Google Chrome and the @fontsource packages for Instrument Serif,
IBM Plex Sans and IBM Plex Mono (npm install @fontsource/instrument-serif
@fontsource/ibm-plex-sans @fontsource/ibm-plex-mono). Set FONTS to their folder.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get("FONTS", os.path.join(ROOT, "node_modules", "@fontsource"))
name, out_pdf = sys.argv[1], sys.argv[2]
proj = os.path.join(ROOT, name, "project")
deck = json.load(open(os.path.join(proj, "deck.json")))
css = open(os.path.join(proj, "deck.css")).read()

faces = ""
for fam, pkg, w, st in [("Instrument Serif", "instrument-serif", 400, "normal"),
                        ("Instrument Serif", "instrument-serif", 400, "italic"),
                        ("IBM Plex Sans", "ibm-plex-sans", 400, "normal"),
                        ("IBM Plex Sans", "ibm-plex-sans", 600, "normal"),
                        ("IBM Plex Sans", "ibm-plex-sans", 700, "normal"),
                        ("IBM Plex Mono", "ibm-plex-mono", 500, "normal"),
                        ("IBM Plex Mono", "ibm-plex-mono", 600, "normal")]:
    faces += (f'@font-face{{font-family:"{fam}";font-weight:{w};font-style:{st};'
              f'src:url("file://{FONTS}/{pkg}/files/{pkg}-latin-{w}-{st}.woff2")}}\n')

extra = """@page { size: 1920px 1080px; margin: 0; }
html, body { margin: 0; padding: 0; }
section { width: 1920px; height: 1080px; position: relative; overflow: hidden; page-break-after: always; }
aside { display: none; }
svg.arr { display: block; background: none; }"""
ARROW = ('<svg class="arr" width="44" height="22" viewBox="0 0 44 22" aria-hidden="true">'
         '<path d="M0 7h26V0l18 11-18 11v-7H0z" fill="#D94E1F"/></svg>')

body = ""
for sid in deck["order"]:
    html = open(os.path.join(proj, "slides", sid + ".html")).read()
    body += re.sub(r'<x-shape kind="arrow-right" class="arr"></x-shape>', ARROW, html)

page = (f"<!doctype html><html><head><meta charset='utf-8'><title>{deck['title']}</title>"
        f"<style>{faces}{css}{extra}</style></head><body>{body}</body></html>")
tmp = os.path.join(ROOT, f"export_{name}.html")
open(tmp, "w").write(page)
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                "--no-pdf-header-footer", "--allow-file-access-from-files",
                "--virtual-time-budget=6000", f"--print-to-pdf={out_pdf}", f"file://{tmp}"],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
print(out_pdf)
