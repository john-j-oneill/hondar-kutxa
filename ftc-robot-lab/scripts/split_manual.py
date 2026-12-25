#!/usr/bin/env python3
"""Split a game manual into pages and list its rules, figures and tables.

    python3 scripts/split_manual.py games/<GAME>

Reads games/<GAME>/manual.pdf and writes games/<GAME>/manual/:
    text/p001.txt   page text, laid out like the page
    raw/p001.txt    page text in reading order (used to check quotes)
    pages/p001.png  picture of the page
    rules.csv       rule number, page, first line
    captions.csv    figure or table label, page, caption line
    summary.json    page count, and anything that looks wrong
Page numbers are PDF page numbers. Needs poppler (pdftotext, pdftoppm).
"""
import csv, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# Normally at the margin; further in only if marked with a *
RULE = re.compile(r"^(?:\s{0,4}|\s{0,10}(?=\S+\s+\*))<?([A-Z]{1,3}\d{2,3})>?\s+\*?\s*([A-Z0-9].*)")
CAPTION = re.compile(r"\b((?:Figure|Table|CAD Reference)\s+\d+(?:[-.]\d+)*)\b(:?)\s*(.*?)(?=\s{3,}(?:Figure|Table)\s+\d|$)")
PRINTED = re.compile(r"\b(\d+) of (\d+)\s*$", re.M)


def pages(pdf, *flags):
    out = subprocess.run(["pdftotext", *flags, str(pdf), "-"], check=True,
                         capture_output=True, text=True).stdout.split("\f")
    return out[:-1] if out and not out[-1].strip() else out


def main(game):
    pdf, out = game / "manual.pdf", game / "manual"
    if not pdf.exists():
        sys.exit(f"missing {pdf}")
    for d in ("text", "raw", "pages"):
        (out / d).mkdir(parents=True, exist_ok=True)
        for old in (out / d).iterdir():
            old.unlink()
    laid, raw = pages(pdf, "-layout"), pages(pdf)
    rules, repeats, captions, blank, shifted = {}, [], {}, [], []
    for n, text in enumerate(laid, 1):
        (out / "text" / f"p{n:03d}.txt").write_text(text)
        (out / "raw" / f"p{n:03d}.txt").write_text(raw[n - 1])
        if len(text.split()) < 15:
            blank.append(n)
        m = PRINTED.search(text)
        if m and int(m[1]) != n:
            shifted.append({"pdf_page": n, "printed": int(m[1])})
        for line in text.splitlines():
            if m := RULE.match(line):
                if m[1] in rules:
                    repeats.append({"rule": m[1], "page": n, "line": line.strip()})
                else:
                    rules[m[1]] = (n, m[2].strip())
            if "...." in line:      # contents page
                continue
            # A caption is centred, so it starts well in; a mention starts at the margin
            found = list(CAPTION.finditer(line))
            if found and line.startswith("     ") and not line[:found[0].start()].strip():
                for m in found:     # a label with a colon beats one without
                    if m[1] not in captions or (m[2] and not captions[m[1]][2]):
                        captions[m[1]] = (n, m[3].strip(), bool(m[2]))
    jobs = min(os.cpu_count() or 1, 8)      # draw pages a few at a time, side by side
    step = -(-len(laid) // (jobs * 2))
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(lambda a: subprocess.run(
            ["pdftoppm", "-r", "130", "-f", str(a), "-l", str(a + step - 1), "-png",
             str(pdf), str(out / "pages" / "p")], check=True), range(1, len(laid) + 1, step)))
    for f in list((out / "pages").iterdir()):       # poppler pads to the page count
        f.rename(f.with_name(f"p{int(f.stem.split('-')[-1]):03d}.png"))

    groups, gaps = {}, []
    for r in rules:
        groups.setdefault(re.match(r"[A-Z]+\d", r)[0], []).append(r)
    for ids in groups.values():     # G401, G402, G404: G403 is missing
        nums = sorted(int(re.sub(r"\D", "", r)) for r in ids)
        prefix = re.match(r"[A-Z]+", ids[0])[0]
        gaps += [f"{prefix}{k}" for k in range(nums[0], nums[-1]) if k not in nums]
    for name, head, rows in (("rules", ("rule", "page", "first_line"), rules),
                             ("captions", ("label", "page", "caption"), captions)):
        with open(out / f"{name}.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(head)
            w.writerows((k, *v[:2]) for k, v in rows.items())
    summary = dict(pages=len(laid), rules=len(rules), captions=len(captions),
                   nearly_blank_pages=blank, printed_number_differs=shifted,
                   missing_rule_numbers=gaps, repeated_rule_numbers=repeats)
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]))
