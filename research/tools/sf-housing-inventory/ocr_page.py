#!/usr/bin/env python3
"""Re-OCR one page image of an Internet Archive scan, turned upright first.

Many housing-inventory project lists were printed landscape, and the scan's
own OCR reads them sideways into noise. This fetches the page image, asks
tesseract which way is up (--psm 0), rotates, and OCRs it as one block (--psm 6).

    python3 ocr_page.py <item> <leaf> [<leaf> ...]   # leaf is 1-based, as rows.py prints

Writes ocr/<item>_p<leaf>.txt beside the corpus (cwd), and skips any already there.
Needs tesseract on PATH (apt-get install tesseract-ocr).
"""
import os, re, subprocess, sys, time, urllib.request
from PIL import Image

def fetch(item, leaf, path):
    url = f"https://archive.org/download/{item}/page/n{leaf - 1}.jpg"
    req = urllib.request.Request(url, headers={"User-Agent": "know-this-place-research/1.0"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
            return
        except Exception:
            time.sleep(15 * (attempt + 1))
    raise SystemExit(f"could not fetch {url}")

WORDS = set("""the and of units unit bed studio studios rental owner condo condos
total income project sponsor street st ave market rate affordable elderly family
completed year low tenure units* address name mix lower housing corp inc
for at to in non-profit nonprofit sfra live work live/work price""".split())

def score(txt):
    return sum(1 for w in re.findall(r"[A-Za-z/*-]+", txt) if w.lower() in WORDS)

def ocr(im, rot, item, leaf):
    src = f"img/{item}_p{leaf}_r.png"
    (im.rotate(-rot, expand=True) if rot else im).save(src)
    return subprocess.run(["tesseract", src, "-", "--psm", "6"], capture_output=True, text=True).stdout

def main():
    item, leaves = sys.argv[1], [int(x) for x in sys.argv[2:]]
    os.makedirs("ocr", exist_ok=True); os.makedirs("img", exist_ok=True)
    for leaf in leaves:
        out = f"ocr/{item}_p{leaf}.txt"
        if os.path.exists(out):
            continue
        jpg = f"img/{item}_p{leaf}.jpg"
        if not os.path.exists(jpg):
            fetch(item, leaf, jpg); time.sleep(1)
        # Half size is plenty for typescript and makes tesseract four times faster.
        im = Image.open(jpg).convert("L")
        im = im.resize((im.width * 6 // 10, im.height * 6 // 10))
        small = f"img/{item}_p{leaf}_s.png"
        im.save(small)
        osd = subprocess.run(["tesseract", small, "-", "--psm", "0"], capture_output=True, text=True).stdout
        m = re.search(r"Rotate: (\d+)", osd)
        rot = int(m.group(1)) if m else 0
        txt = ocr(im, rot, item, leaf)
        # Tesseract's orientation guess fails on some sparse landscape tables;
        # when the text reads as noise, try the other turns and keep the best.
        if score(txt) < 25:
            for r in (0, 90, 270, 180):
                if r == rot:
                    continue
                t = ocr(im, r, item, leaf)
                if score(t) > score(txt):
                    txt, rot = t, r
        with open(out, "w") as f:
            f.write(f"# {item} leaf {leaf} rotated {rot}\n{txt}")
        print(out, rot)

if __name__ == "__main__":
    main()
