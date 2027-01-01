#!/usr/bin/env python3
"""Rebuild table rows from an Internet Archive _djvu.xml scan.

The plain _djvu.txt of the housing-inventory volumes reads table pages column
by column, so an address and its unit count end up hundreds of lines apart.
This groups every word on a page by its vertical centre and prints each visual
row left to right, with " | " where the horizontal gap is wide (a column break).

    python3 rows.py <item>_djvu.xml [--pages 30-45] [--grep REGEX]

Output: one line per row, prefixed "p<leaf>:" where leaf is the 1-based page
image number (the n in archive.org/details/<item>/page/n<leaf-1>).
"""
import re, sys, argparse, xml.etree.ElementTree as ET

def pages(path):
    for ev, el in ET.iterparse(path, events=("end",)):
        if el.tag == "OBJECT":
            words = []
            for w in el.iter("WORD"):
                c = [int(v) for v in w.get("coords").split(",")[:4]]
                x0, y1, x1, y0 = c  # left, bottom, right, top
                t = (w.text or "").strip()
                if t:
                    words.append((x0, x1, y0, y1, t))
            yield int(el.get("width") or 0), words
            el.clear()

def rows(words, width):
    words.sort(key=lambda w: (w[2] + w[3]) / 2)
    out = []
    for w in words:
        yc, h = (w[2] + w[3]) / 2, max(1, w[3] - w[2])
        if out and abs(out[-1][0] - yc) < h * 0.55:
            out[-1][1].append(w)
            n = len(out[-1][1]); out[-1][0] = (out[-1][0] * (n - 1) + yc) / n
        else:
            out.append([yc, [w]])
    gap = max(40, width * 0.025)
    lines = []
    for yc, ws in out:
        ws.sort()
        s, prev = "", None
        for w in ws:
            if prev is not None:
                s += " | " if w[0] - prev > gap else " "
            s += w[4]; prev = w[1]
        lines.append(s)
    return lines

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xml"); ap.add_argument("--pages"); ap.add_argument("--grep")
    a = ap.parse_args()
    lo, hi = (map(int, a.pages.split("-")) if a.pages else (1, 10**9))
    rx = re.compile(a.grep, re.I) if a.grep else None
    for i, (width, words) in enumerate(pages(a.xml), 1):
        if i < lo or i > hi: continue
        for line in rows(words, width):
            if rx is None or rx.search(line):
                print(f"p{i}: {line}")

if __name__ == "__main__":
    main()
