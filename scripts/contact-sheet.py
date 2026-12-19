#!/usr/bin/env python3
"""Lay out many concept sketches (SVGs) in a grid with labels, for side-by-side comparison.

Usage: python contact_sheet.py concepts/*.svg -o concepts.png [--cols 3] [--cell 360]
"""
import argparse, io, os
import cairosvg
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("svgs", nargs="+")
ap.add_argument("-o", "--out", default="concepts.png")
ap.add_argument("--cols", type=int, default=3)
ap.add_argument("--cell", type=int, default=360)
a = ap.parse_args()

try:
    font = ImageFont.truetype("/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf", 15)
except Exception:
    font = ImageFont.load_default()

n = len(a.svgs)
rows = (n + a.cols - 1) // a.cols
pad, lab = 20, 34
W = a.cols * (a.cell + pad) + pad
H = rows * (a.cell + lab + pad) + pad
sheet = Image.new("RGB", (W, H), (250, 249, 246))
d = ImageDraw.Draw(sheet)
for i, p in enumerate(a.svgs):
    r, c = divmod(i, a.cols)
    x = pad + c * (a.cell + pad)
    y = pad + r * (a.cell + lab + pad)
    d.rectangle([x, y, x + a.cell, y + a.cell], fill=(255, 255, 255), outline=(225, 223, 217))
    png = cairosvg.svg2png(url=p, output_width=a.cell - 60)
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    if im.height > a.cell - 60:
        im = im.resize((int(im.width * (a.cell - 60) / im.height), a.cell - 60))
    sheet.paste(im, (x + (a.cell - im.width) // 2, y + (a.cell - im.height) // 2), im)
    d.text((x, y + a.cell + 8), f"{i+1}. {os.path.splitext(os.path.basename(p))[0]}", fill=(60, 60, 65), font=font)
sheet.save(a.out)
print(f"saved {a.out} ({n} concepts)")
