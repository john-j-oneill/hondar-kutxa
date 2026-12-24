#!/usr/bin/env python3
"""Turn a team's report into a PDF and check it.

    python3 scripts/report.py teams/<TEAM>/<GAME> [--pictures DIR ...]

Reads report/report.html (what goes inside <body>), its pictures and report/tokens.json. Writes report.pdf.
<!--TOKENS--> in the text becomes the token table. Exits 1 if it isn't 2 or 3 pages, or a picture is missing.
--pictures only trims the PNGs in those folders into report/*.jpg.
"""
import html, json, re, subprocess, sys
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[2:3] not in ([], ["--pictures"]):
    sys.exit(__doc__)
home = Path(sys.argv[1]).resolve()
src = home / "report"
if len(sys.argv) > 2:
    from PIL import Image, ImageChops
    src.mkdir(exist_ok=True)
    for f in (p for d in sys.argv[3:] for p in sorted(Path(d).glob("*.png"))):
        im = Image.open(f).convert("RGB")
        a, b, c, d = ImageChops.difference(im, Image.new("RGB", im.size, im.getpixel((3, 3)))).convert("L").point(lambda v: 255 * (v > 12)).getbbox()
        im = im.crop((max(0, a - 20), max(0, b - 20), min(im.width, c + 20), min(im.height, d + 20)))
        im.thumbnail((1200, 1200))
        im.save(src / f"{f.stem}.jpg", quality=88)
        print(src / f"{f.stem}.jpg")
    sys.exit()
text = (src / "report.html").read_text()
bad = []
for p in re.findall(r'<img[^>]*src="([^"]+)"', text):
    if not (src / p).is_file():
        bad.append(f"no picture {p}")
for word in ("<script", "http://", "TODO"):
    if word in text:
        bad.append(f"{word} in the text")
if "<!--TOKENS-->" not in text:
    bad.append("no <!--TOKENS--> line")
rows = [r for r in json.loads((src / "tokens.json").read_text()) if r["counted"]]
m = lambda n: f"{n / 1e6:.1f}M" if n >= 99500 else f"{n / 1e6:.2f}M"
total = [sum(r[k] for r in rows) for k in ("read", "reread", "written", "total")]
table = "<table class=num><tr><th>Where<th>Agents<th>New text read<th>Reread<th>Written<th>Total</tr>" + "".join(
    f"<tr><td>{html.escape(r['what'])}<td>{r['agents'] or ''}<td>{m(r['read'])}<td>{m(r['reread'])}<td>{m(r['written'])}<td>{m(r['total'])}</tr>" for r in rows
) + "<tr class=sum><td>Total<td>" + str(sum(r["agents"] or 0 for r in rows)) + "".join(f"<td>{m(t)}" for t in total) + "</tr></table><p class=small>Counted before this report was written.</p>"

CSS = """@page{size:letter;margin:13mm 15mm 14mm}*{box-sizing:border-box}
body{margin:0;font:9.6pt/1.38 'Liberation Sans',Arial,sans-serif;color:#1d2320}
h1{font-size:20pt;line-height:1.15;margin:0 0 1mm}h2{font-size:12.5pt;margin:4.5mm 0 1.5mm;padding-top:1.5mm;border-top:.4mm solid #1f5f4a;break-after:avoid}
h3{font-size:10pt;margin:0 0 .5mm}p{margin:0 0 1.8mm}ul,ol{margin:0 0 2mm;padding-left:5mm}li{margin-bottom:.7mm}.lead{color:#4d5852;font-size:10.5pt}
table{border-collapse:collapse;width:100%;margin:0 0 2mm;font-size:9pt}th{text-align:left;color:#4d5852;font-weight:600}td,th{padding:.8mm 1.5mm;border-bottom:.2mm solid #cfd5d1;vertical-align:top}
tr,li{break-inside:avoid}p:has(+ol),p:has(+ul),p:has(+table){break-after:avoid}.num td+td,.num th+th{text-align:right}.sum td{font-weight:700}img{display:block;max-width:100%}
.top{display:grid;grid-template-columns:1.15fr 1fr;gap:6mm;align-items:center}.cuts{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm}.cuts>div{break-inside:avoid}
.cuts img{width:100%;height:36mm;object-fit:contain;background:#f4f4f2;margin-bottom:1.5mm}.small{font-size:8.3pt;color:#4d5852}"""
page = src / "page.html"
page.write_text(f"<!DOCTYPE html><html lang=en><head><meta charset=utf-8><title>{html.escape(home.parent.name)} {html.escape(home.name)}</title><style>{CSS}</style></head><body>{text.replace('<!--TOKENS-->', table)}</body></html>")
JS = """const {chromium}=require('playwright');(async()=>{const [i,o]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+i);
await p.pdf({path:o,preferCSSPageSize:true,printBackground:true,displayHeaderFooter:true,headerTemplate:'<i></i>',footerTemplate:'<div style="font:8px Arial;width:100%;text-align:center;color:#777"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'});await b.close()})()"""
subprocess.run(["node", "-e", JS, "x", str(page), str(home / "report.pdf")], check=True)
page.unlink()
pages = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", home / "report.pdf"], capture_output=True, text=True, check=True).stdout)[1])
if pages not in (2, 3):
    bad.append(f"{pages} pages, should be 2 or 3")
for b in bad:
    print("PROBLEM", b)
print(f"{pages} pages, {(home / 'report.pdf').stat().st_size / 1e6:.1f} MB, {len(bad)} problems")
sys.exit(bool(bad))
