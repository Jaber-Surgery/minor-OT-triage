"""Local preview: stitch a deck's slides into one HTML page (1920x1080 pages)
and print it to PDF with headless Chrome, so layout can be checked before publishing."""
import json, os, subprocess, sys

ROOT = "/home/claude/lecture"
FONTS = "/home/claude/fonts/node_modules/@fontsource"
name = sys.argv[1]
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

preview_css = """
@page { size: 1920px 1080px; margin: 0; }
html, body { margin: 0; padding: 0; }
section { width: 1920px; height: 1080px; position: relative; overflow: hidden; page-break-after: always; }
aside { display: none; }
x-shape { display: block; }
.guide { position: absolute; left: 0; top: 952px; width: 1920px; height: 0; border-top: 2px dashed magenta; }
"""
body = ""
for sid in deck["order"]:
    html = open(os.path.join(proj, "slides", sid + ".html")).read()
    html = html.replace("</section>", '<div class="guide"></div></section>')
    body += html
page = f"<!doctype html><html><head><meta charset='utf-8'><style>{faces}{css}{preview_css}</style></head><body>{body}</body></html>"
out_html = os.path.join(ROOT, f"preview_{name}.html")
open(out_html, "w").write(page)
out_pdf = os.path.join(ROOT, f"preview_{name}.pdf")
subprocess.run(["timeout", "90", "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
                "--no-pdf-header-footer", "--allow-file-access-from-files", "--virtual-time-budget=6000",
                f"--print-to-pdf={out_pdf}", f"file://{out_html}"],
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
print(out_pdf)
