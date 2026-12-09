#!/usr/bin/env python3
"""Vektorisiert das bestehende ReEntOpti-Logo (grünes Euro-/C-Zeichen mit Re|Ent|Opti) als SVG.
Nachzeichnung nach der vom Kunden bereitgestellten Logo-Vorlage; Schriften werden in Pfade umgewandelt,
die SVG-Dateien benötigen also keine Webfonts. Aufruf: python3 tools/make_logo.py
Benötigt: fontTools (pip install fonttools brotli) sowie die Schriftdateien in tools/logo-fonts/.
"""
import os
import re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOLD = TTFont(os.path.join(HERE, "logo-fonts", "heros-cn-700.woff"))
LIGHT = TTFont(os.path.join(ROOT, "assets", "fonts", "source-sans-3.woff2"))


def run(font, text, x, baseline, size, width=None):
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    names = [cmap[ord(c)] for c in text]
    adv = sum(gs[n].width for n in names) * size / upm
    sx = (width / adv) if width else 1.0
    pen = SVGPathPen(gs)
    cx = 0
    for n in names:
        s = size / upm
        t = TransformPen(pen, (s * sx, 0, 0, -s, x + cx * sx, baseline))
        gs[n].draw(t)
        cx += gs[n].width * s
    return re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group(0)):.1f}".rstrip("0").rstrip("."), pen.getCommands())


def build(green, ink, grey, name):
    W, H = 330, 214
    d_bold = " ".join([
        run(BOLD, "Re", 153, 62, 60, 44),
        run(BOLD, "Ent", 22, 97, 60, 46),
        run(BOLD, "Opti", 118, 173, 60, 72),
    ])
    d_light = " ".join([
        run(LIGHT, "cycling", 200, 62, 31, 108),
        run(LIGHT, "sorgung", 70, 97, 31, 118),
        run(LIGHT, "mierung", 192, 173, 31, 118),
    ])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t">
<title id="t">ReEntOpti – Recycling, Entsorgung, Optimierung</title>
<g fill="none" stroke="{green}" stroke-linecap="butt">
<path d="M146 34 H100 A56 82 0 0 0 100 198 H318" stroke-width="15"/>
<path d="M12 109 H118 M12 124 H118" stroke-width="4.5"/>
</g>
<path fill="{grey}" d="{d_light}"/>
<path fill="{ink}" stroke="{ink}" stroke-width="1.6" stroke-linejoin="round" d="{d_bold}"/>
</svg>
'''
    with open(os.path.join(ROOT, "assets", "img", name), "w", encoding="utf-8") as f:
        f.write(svg)
    print("geschrieben:", name)


if __name__ == "__main__":
    build("#275A2C", "#1A1A17", "#6B6A64", "logo.svg")
    build("#A9D3A0", "#F6F1E7", "#C9C2B3", "logo-negativ.svg")
