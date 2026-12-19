#!/usr/bin/env python3
"""Production hygiene check for logo SVGs.

Usage: python lint_svg.py logo.svg [more.svg ...]
Exit code 1 if any ERROR is found. WARNs are judgement calls.
"""
import re, sys, os
import xml.etree.ElementTree as ET


def lint(path):
    errs, warns, info = [], [], []
    raw = open(path, encoding="utf-8").read()
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as e:
        return [f"invalid XML: {e}"], [], []
    strip = lambda t: t.split("}", 1)[-1]
    tags = [strip(e.tag) for e in root.iter()]

    if not root.get("viewBox"):
        errs.append("missing viewBox (logo won't scale predictably)")
    if "text" in tags or "tspan" in tags:
        errs.append("live <text> found: convert to outlines with text_to_path.py")
    if "image" in tags:
        errs.append("embedded <image>/raster found: logos must be pure vector")
    if re.search(r"data:image", raw):
        errs.append("data-URI raster found")
    for t in ("filter", "foreignObject", "script"):
        if t in tags:
            errs.append(f"<{t}> found: not portable in design/print tools")
    for t in ("mask", "clipPath"):
        if t in tags:
            warns.append(f"<{t}> used: prefer a boolean-style path or fill-rule=evenodd for portability")
    if "style" in tags or re.search(r"\sclass=", raw):
        warns.append("CSS <style>/class found: prefer inline attributes (many tools ignore CSS)")
    if re.search(r"(xlink:href|href)=[\"']https?://", raw):
        errs.append("external reference found")
    if "linearGradient" in tags or "radialGradient" in tags:
        warns.append("gradient used: a strong logo works flat first; ensure a flat version exists")
    if re.search(r"opacity", raw):
        warns.append("opacity used: transparency breaks one-colour/print reproduction")

    colours = set(c.lower() for c in re.findall(r"#[0-9a-fA-F]{3,8}\b", raw))
    colours |= set(m.lower() for m in re.findall(r'(?:fill|stroke)="(?!none|url|currentColor|#)([a-zA-Z]+)"', raw))
    info.append(f"colours ({len(colours)}): {', '.join(sorted(colours)) or 'none (inherits)'}")
    if len(colours) > 4:
        warns.append(f"{len(colours)} colours: logos rarely need more than 2-3")

    # node estimate
    nodes = 0
    for e in root.iter():
        if strip(e.tag) == "path":
            nodes += len(re.findall(r"[MmLlHhVvCcSsQqTtAaZz]", e.get("d", "")))
    info.append(f"path commands: {nodes}")
    if nodes > 400:
        warns.append(f"{nodes} path commands: unusually complex for a logo; simplify")
    # precision
    long_nums = re.findall(r"\d+\.\d{4,}", raw)
    if len(long_nums) > 10:
        warns.append("many coordinates with 4+ decimals: round to 2 for clean editing")
    if any(e.get("stroke") not in (None, "none") for e in root.iter()):
        warns.append("strokes used: also deliver an outlined version so scaling/editing is predictable")
    info.append(f"size: {os.path.getsize(path)/1024:.1f} KB")
    if os.path.getsize(path) > 100_000:
        warns.append("file > 100 KB: far larger than a logo should be")
    return errs, warns, info


if __name__ == "__main__":
    bad = False
    for p in sys.argv[1:]:
        e, w, i = lint(p)
        print(f"\n== {p}")
        for x in e: print("  ERROR", x)
        for x in w: print("  WARN ", x)
        for x in i: print("  info ", x)
        if not e and not w: print("  clean")
        bad |= bool(e)
    sys.exit(1 if bad else 0)
