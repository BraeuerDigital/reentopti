#!/usr/bin/env python3
"""Erzeugt die Logo-Dateien aus der Original-Logovorlage des Kunden (tools/logo-original-kunde.png).
Das Grün #469646 wird exakt aus dem Original übernommen. Weiß wird transparent, Kantenglättung bleibt erhalten.
Ausgabe: assets/img/logo.webp/.png (für helle Flächen), logo-negativ.webp (Schrift hell, für dunkle Flächen).
Aufruf: python3 tools/make_logo.py   (benötigt Pillow)
"""
import os
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GREEN = (0x46, 0x96, 0x46)
INK = (0x1B, 0x1C, 0x19)
LIGHT = (0xEF, 0xEC, 0xE4)


def build():
    src = Image.open(os.path.join(HERE, "logo-original-kunde.png")).convert("RGB")
    w, h = src.size
    src = src.crop((0, 40, w, h))          # schwarzen Balken (Bildschirmrand) oben entfernen
    px = src.load()
    W, H = src.size
    pos = Image.new("RGBA", (W, H))
    neg = Image.new("RGBA", (W, H))
    pp, nn = pos.load(), neg.load()
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            if g - r > 18 and g - b > 18:  # grüner Anteil
                a = max(0, min(255, round((255 - r) / (255 - GREEN[0]) * 255)))
                pp[x, y] = GREEN + (a,)
                nn[x, y] = GREEN + (a,)
            else:
                a = 255 - min(r, g, b)
                a = 0 if a < 8 else a
                pp[x, y] = INK + (a,)
                nn[x, y] = LIGHT + (a,)
    box = pos.getbbox()
    pad = 6
    box = (box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad)
    for img, name in ((pos, "logo"), (neg, "logo-negativ")):
        im = img.crop(box)
        im.save(os.path.join(ROOT, "assets", "img", name + ".webp"), "WEBP", quality=92, method=6)
        if name == "logo":
            im.save(os.path.join(ROOT, "assets", "img", "logo.png"), optimize=True)
        print("geschrieben:", name, im.size)
    # Favicon: das „R“ aus dem Original-Logo auf hellem Grund
    r_box = (box[0] + pad, box[1] + pad, box[0] + pad + int((box[3] - box[1]) * 0.36), box[1] + pad + int((box[3] - box[1]) * 0.62))
    rr = pos.crop(r_box)
    rr = rr.crop(rr.getbbox())
    for s in (32, 180, 192, 512):
        canvas = Image.new("RGBA", (s, s), LIGHT + (255,))
        t = rr.copy()
        t.thumbnail((int(s * .72), int(s * .72)), Image.LANCZOS)
        canvas.alpha_composite(t, ((s - t.width) // 2, (s - t.height) // 2))
        canvas.convert("RGB").save(os.path.join(ROOT, "assets", "img", f"icon-{s}.png"), optimize=True)
    print("Icons geschrieben")
    return pos.crop(box).size


if __name__ == "__main__":
    print(build())
