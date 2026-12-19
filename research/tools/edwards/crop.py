#!/usr/bin/env python3
"""A reader's crops of one Edwards Abstract page image (1910s volumes: four columns).

usage: crop.py IMG_DIR OUT_DIR N                 -> OUT_DIR/nN_s.jpg, the page at 1000 px wide
       crop.py IMG_DIR OUT_DIR N COL Y0 Y1       -> OUT_DIR/nN_cCOL_<k>.jpg, column COL (1-4)
                                                    from overview y Y0 to Y1, full size, in
                                                    pieces at most 1100 px tall, 60 px overlap

Y0 and Y1 are pixel rows of the 1000-px overview (Read nN_s.jpg first). The column
bounds overlap by about 70 px, so a line at a column's edge appears in both crops.
Needs ImageMagick's `convert` and `identify`; nothing else.
"""
import os, subprocess, sys

img_dir, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
src = os.path.join(img_dir, f"n{n}.jpg")
os.makedirs(out, exist_ok=True)
w, h = map(int, subprocess.check_output(["identify", "-format", "%w %h", src]).split())
if len(sys.argv) == 4:
    dst = os.path.join(out, f"n{n}_s.jpg")
    subprocess.check_call(["convert", src, "-resize", "1000x", dst])
    print(dst, f"(page {w}x{h}; overview scale {w / 1000:.3f})")
    sys.exit()
col, y0, y1 = int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
k = w / 1000
# column bounds as fractions of the page width (four columns, 1917 layout)
B = [(0.0, 0.275), (0.250, 0.510), (0.485, 0.745), (0.720, 1.0)]   # outer columns run to the page edge (a reader lost characters at 0.015 / 0.985)
x0, x1 = int(B[col - 1][0] * w), int(B[col - 1][1] * w)
top, bot = max(0, int(y0 * k) - 20), min(h, int(y1 * k) + 20)
i, y = 0, top
while y < bot:
    hh = min(1100, bot - y)
    i += 1
    dst = os.path.join(out, f"n{n}_c{col}_{i}.jpg")
    subprocess.check_call(["convert", src, "-crop", f"{x1 - x0}x{hh}+{x0}+{y}", "+repage", dst])
    print(dst)
    if y + hh >= bot:
        break
    y += hh - 60
