#!/usr/bin/env python3
"""Render an SVG to PNG so you can actually look at it.

Usage: python render.py logo.svg --size 800 -o render.png [--bg "#ffffff"] [--flip h|v]
--flip is a critique aid: mirrored logos expose balance and curve flaws.
"""
import argparse, io, sys
import cairosvg
from PIL import Image, ImageOps


def render(svg_path, size=800, bg=None, flip=None):
    png = cairosvg.svg2png(url=svg_path, output_width=size, output_height=None)
    im = Image.open(io.BytesIO(png)).convert("RGBA")
    if bg:
        base = Image.new("RGBA", im.size, bg)
        base.alpha_composite(im)
        im = base
    if flip == "h":
        im = ImageOps.mirror(im)
    elif flip == "v":
        im = ImageOps.flip(im)
    return im


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("svg")
    ap.add_argument("--size", type=int, default=800)
    ap.add_argument("-o", "--out", default="render.png")
    ap.add_argument("--bg", default="#ffffff", help="background colour, or 'none' for transparent")
    ap.add_argument("--flip", choices=["h", "v"])
    a = ap.parse_args()
    im = render(a.svg, a.size, None if a.bg == "none" else a.bg, a.flip)
    im.save(a.out)
    print(f"saved {a.out} ({im.width}x{im.height})")
