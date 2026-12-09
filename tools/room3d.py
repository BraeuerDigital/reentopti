"""3D-Raum für die Startseite: ein Zimmer als Architekturmodell aus Holz, Karton und Leinen.

Reines HTML/CSS 3D (keine Bibliothek). Jedes Möbelstück besteht aus Quadern (Flächen als <i>-Elemente).
Beim Scrollen setzt assets/js/main.js die Stufe (data-stage 0–3) am Element .room-scene:
  0 Sichten        – der Raum ist voll
  1 Bewerten       – Wertmarken (Logo-Grün) erscheinen auf Dingen mit Wert
  2 Verwerten      – Stücke mit Wert verlassen den Raum durch die Tür
  3 Raum schaffen  – der Rest geht, Licht fällt herein, die Tür steht offen
Ohne JavaScript oder bei reduzierter Bewegung bleibt alles benutzbar (Stufen ohne Übergang).
"""

W, D, H = 560, 460, 300   # Raum: Breite (x), Tiefe (y), Wandhöhe (z) in px


def cuboid(x, y, w, d, h, mat, z=0, extra=""):
    """Quader mit fünf sichtbaren Flächen (ohne Boden). mat = Materialklasse (karton, holz, stoff, …)."""
    return (f'<b class="cb {mat}" style="left:{x}px;top:{y}px;width:{w}px;height:{d}px;--h:{h}px;--z:{z}px">'
            f'<i class="f-top"></i><i class="f-n"></i><i class="f-s"></i><i class="f-w"></i><i class="f-e"></i>{extra}</b>')


def tag(x, y, z):
    """Wertmarke: Papieranhänger mit grünem Punkt, liegt oben auf einem Gegenstand."""
    return f'<b class="tag" style="left:{x}px;top:{y}px;--z:{z}px"></b>'


def group(leave, parts, cls=""):
    return f'<b class="grp l{leave} {cls}">{"".join(parts)}</b>'


def room_html(stage=0):
    # Möbel (Koordinaten im Grundriss, Ursprung = hintere linke Ecke)
    sessel = group(2, [
        cuboid(318, 92, 104, 92, 38, "stoff"),          # Sitz
        cuboid(318, 74, 104, 20, 98, "stoff dunkel"),   # Lehne
        cuboid(318, 92, 16, 92, 62, "stoff dunkel"),    # Armlehnen
        cuboid(406, 92, 16, 92, 62, "stoff dunkel"),
        tag(352, 120, 40),
    ], "sessel")
    schrank = group(2, [
        cuboid(18, 214, 46, 150, 176, "holz schrank"),
        tag(28, 262, 178),
    ], "schrank")
    kommode = group(2, [
        cuboid(150, 18, 120, 44, 78, "holz kommode"),
        tag(196, 28, 80),
    ], "kommode")
    kartons_hinten = group(3, [
        cuboid(456, 30, 84, 70, 62, "karton"),
        cuboid(462, 36, 72, 60, 50, "karton", z=62),
        cuboid(470, 118, 70, 62, 56, "karton"),
    ])
    kartons_vorn = group(3, [
        cuboid(176, 300, 78, 64, 48, "karton"),
        cuboid(268, 330, 64, 56, 42, "karton"),
        cuboid(186, 306, 60, 52, 40, "karton hell", z=48),
        cuboid(372, 288, 88, 70, 54, "karton"),
    ])
    stapel = group(1, [   # lose Säcke/Kisten: gehen schon beim Sichten (sortiert)
        cuboid(96, 150, 58, 46, 30, "kiste"),
        cuboid(104, 158, 44, 34, 22, "kiste hell", z=30),
    ])
    teppich = group(3, ['<b class="rug" style="left:150px;top:150px;width:240px;height:150px"></b>'])

    floor = (f'<b class="floor" style="width:{W}px;height:{D}px"><b class="sun"></b></b>'
             # Rückwand (entlang x, oben) mit Fenster
             f'<b class="wall wall-n" style="width:{W}px;height:{H}px"><b class="window"><i></i></b></b>'
             # Seitenwand (entlang y, links) mit Tür
             f'<b class="wall wall-w" style="width:{H}px;height:{D}px"><b class="doorway"><b class="door"></b></b></b>')

    objs = teppich + stapel + kommode + schrank + sessel + kartons_hinten + kartons_vorn
    return (f'<div class="room-scene" data-stage="{stage}" aria-hidden="true">'
            f'<div class="room-cam"><div class="room" style="width:{W}px;height:{D}px">{floor}{objs}</div></div></div>')
