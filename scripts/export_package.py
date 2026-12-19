#!/usr/bin/env python3
"""Build the delivery package from a finished logo.

Needs: primary.svg (full lockup). Optional: mark.svg, wordmark.svg (separate layers).
Creates in OUT: mono-black.svg, mono-white.svg, app-icon.svg, png/ exports, favicon sizes.

Usage: python export_package.py --primary primary.svg [--mark mark.svg] [--wordmark wordmark.svg] \
        --out /mnt/user-data/outputs/brand-logo [--tile "#14110F"] [--tile-mark "#F6F1E9"]

Mono variants recolour every fill/stroke to one colour. (If the design relies on colour to
separate shapes, hand-author the mono version instead and say so.)
"""
import argparse, os, re, shutil, io
import cairosvg
from PIL import Image


def recolour(svg_text, colour):
    s = re.sub(r'(fill|stroke)="(?!none|url)[^"]*"', lambda m: f'{m.group(1)}="{colour}"', svg_text)
    # root-level default for shapes with no explicit fill
    if 'fill="' not in s.split(">", 1)[0]:
        s = s.replace("<svg", f'<svg fill="{colour}"', 1)
    return s


def inner_and_viewbox(svg_text):
    vb = re.search(r'viewBox="([^"]+)"', svg_text).group(1).split()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg_text, re.S).group(1)
    return [float(v) for v in vb], inner


def app_icon(mark_svg_text, tile, mark_col):
    (x, y, w, h), inner = inner_and_viewbox(recolour(mark_svg_text, mark_col))
    side = 512
    target = side * 0.58
    sc = target / max(w, h)
    tx = (side - w * sc) / 2 - x * sc
    ty = (side - h * sc) / 2 - x * 0 - y * sc - side * 0.02  # optical centre ~2% high
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}">'
            f'<rect width="{side}" height="{side}" rx="{side*0.22:.0f}" fill="{tile}"/>'
            f'<g transform="translate({tx:.2f} {ty:.2f}) scale({sc:.4f})">{inner}</g></svg>')


def png(svg_text, path, px, bg=None):
    data = cairosvg.svg2png(bytestring=svg_text.encode(), output_width=px, background_color=bg)
    open(path, "wb").write(data)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--primary", required=True)
    ap.add_argument("--mark")
    ap.add_argument("--wordmark")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tile", default="#14110F")
    ap.add_argument("--tile-mark", default="#F6F1E9")
    a = ap.parse_args()
    os.makedirs(os.path.join(a.out, "png"), exist_ok=True)
    prim = open(a.primary).read()
    shutil.copy(a.primary, os.path.join(a.out, "primary.svg"))
    open(os.path.join(a.out, "mono-black.svg"), "w").write(recolour(prim, "#000000"))
    open(os.path.join(a.out, "mono-white.svg"), "w").write(recolour(prim, "#FFFFFF"))
    mark_txt = None
    if a.mark:
        shutil.copy(a.mark, os.path.join(a.out, "mark-only.svg"))
        mark_txt = open(a.mark).read()
    if a.wordmark:
        shutil.copy(a.wordmark, os.path.join(a.out, "wordmark-only.svg"))
    if mark_txt:
        icon = app_icon(mark_txt, a.tile, a.tile_mark)
        open(os.path.join(a.out, "app-icon.svg"), "w").write(icon)
        png(icon, os.path.join(a.out, "png", "app-icon-1024.png"), 1024)
        png(icon, os.path.join(a.out, "png", "apple-touch-icon-180.png"), 180)
        for px in (32, 16):
            png(mark_txt, os.path.join(a.out, "png", f"favicon-{px}.png"), px)
    for px in (512, 1024, 2048):
        png(prim, os.path.join(a.out, "png", f"primary-{px}.png"), px)
    png(recolour(prim, "#FFFFFF"), os.path.join(a.out, "png", "primary-white-1024.png"), 1024)
    print("package written to", a.out)
    for r, _, fs in os.walk(a.out):
        for f in sorted(fs):
            print("  ", os.path.relpath(os.path.join(r, f), a.out))
