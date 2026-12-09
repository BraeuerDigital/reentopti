"""Erzeugt dekorative Materialgrafiken (SVG) für das Raum-Design:
   - assets/img/blatt-schatten.svg: weicher Schattenwurf von Zweigen auf der Wand
   - assets/img/ziegel.svg: kachelbare Ziegelwand mit Farbvariation
Rein dekorativ (keine Fotos, keine KI-Bilder). Zufallswerte mit festem Seed."""
import math, random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "img"
rnd = random.Random(7)

# ---------------- Zweigschatten
W, H = 900, 1000
parts = []
def branch(x, y, ang, length, depth):
    pts = [(x, y)]
    leaves = []
    seg = 22
    n = int(length / seg)
    for i in range(n):
        ang += rnd.uniform(-.13, .13)
        x += math.cos(ang) * seg; y += math.sin(ang) * seg
        pts.append((x, y))
        if i > 1 and rnd.random() < .6:
            for side in (-1, 1):
                if rnd.random() < .8:
                    la = ang + side * rnd.uniform(.5, 1.1)
                    L = rnd.uniform(34, 62) * (1 - i / (n * 1.6))
                    cx = x + math.cos(la) * L * .55; cy = y + math.sin(la) * L * .55
                    leaves.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{L*.52:.1f}" ry="{L*.2:.1f}" transform="rotate({math.degrees(la):.1f} {cx:.1f} {cy:.1f})"/>')
        if depth > 0 and rnd.random() < .09:
            branch(x, y, ang + rnd.choice((-1, 1)) * rnd.uniform(.4, .8), length * .45, depth - 1)
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    parts.append(f'<path d="{d}" fill="none" stroke-width="{2.5 + depth*1.5:.1f}" stroke-linecap="round"/>')
    parts.extend(leaves)

for (x, y, a, l) in [(-40, 140, .32, 820), (-60, 520, .05, 700), (140, -40, 1.2, 520), (-50, 880, -.45, 460)]:
    branch(x, y, a, l, 2)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs><filter id="b" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9"/></filter></defs>
<g filter="url(#b)" fill="#28301f" stroke="#28301f">{''.join(parts)}</g></svg>'''
(OUT / "blatt-schatten.svg").write_text(svg)

# ---------------- Ziegelwand (kachelbar)
bw, bh, m = 60, 22, 4
cols, rows = 8, 10
TW, TH = cols * (bw + m), rows * (bh + m)
pal = ["#9E5236", "#A95B3C", "#8C4630", "#B4684A", "#93503A", "#A1613F", "#B0705A", "#874332"]
bricks = []
for r in range(rows):
    off = 0 if r % 2 == 0 else (bw + m) / 2
    for c in range(-1, cols + 1):
        x = c * (bw + m) + off; y = r * (bh + m) + m / 2
        if x > TW or x + bw < 0:
            continue
        col = rnd.choice(pal)
        op = rnd.uniform(.0, .28)
        bricks.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw}" height="{bh}" rx="1.5" fill="{col}"/>')
        if op > .18:
            bricks.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw}" height="{bh}" rx="1.5" fill="#E9DCCB" opacity="{op-.1:.2f}"/>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}">
<defs><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .35 0"/><feComposite in2="SourceGraphic" operator="in"/></filter></defs>
<rect width="{TW}" height="{TH}" fill="#C9BBA8"/>
<g>{''.join(bricks)}</g>
<rect width="{TW}" height="{TH}" filter="url(#n)" opacity=".55"/></svg>'''
(OUT / "ziegel.svg").write_text(svg)
print("ok", (OUT / "blatt-schatten.svg").stat().st_size, (OUT / "ziegel.svg").stat().st_size)
