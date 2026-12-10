# ReEntOpti – Fotorealistischer Film-Hero „Raum schaffen. Werte erhalten.“

Stand: 10.12.2026. Ersetzt den CSS-3D-Raum aus dem Neukonzept vom 09.12.2026 vollständig (`tools/room3d.py` gelöscht, auch auf „Über uns“ entfernt).
Sicherung vorher: Branch `backup/vor-foto-hero-2026-12-10` (Stand `0bc26da`).

## 1. Konzept

**Ein Raum atmet aus.** Die Startseite beginnt in einem Altbauzimmer im Morgenlicht. Es ist voll mit Sessel, Kommode, Stuhl, Teppich, Bildern und Umzugskartons. Beim Scrollen fährt die Kamera langsam auf das Fenster zu. Das Licht, das durch das Fenster fällt, breitet sich wie eine Welle im Raum aus und nimmt die Gegenstände Schritt für Schritt mit:

1. Zuerst verschwinden Kartons, Bücher und Kleinteile.
2. Danach gehen die großen Möbel.
3. Am Ende steht ein leerer, heller Raum mit Fischgrätparkett und Sonnenflecken an der Wand.

Die Schritte Sichten, Bewerten, Verwerten und Raum schaffen laufen synchron mit.

Gleich darunter folgt der Abschnitt **„Werte erhalten“**. Dort sind drei freigestellte Stücke wie Studioaufnahmen inszeniert:
- der Stuhl, verlinkt zum Antiquitäten-Ankauf
- Bücher mit Taschenuhr, verlinkt zur Nachlassverwertung
- die Kartons, verlinkt zur Haushaltsauflösung

Die Botschaft: Was den Raum verlässt, ist nicht verloren.

## 2. Technik

- **Drei deckungsgleiche Raumzustände** (voll, halb, leer) liegen übereinander. Der Übergang ist keine flache Überblendung. Eine weiche, elliptische Maske wächst vom Fenster aus und wird von einer warmen Lichtwelle begleitet. Dazu kommen eine langsame Kamerafahrt (Zoom 1,03 → 1,14 Richtung Fenster) und eine Lichtstimmung, die sich von gedämpft zu hell öffnet.
- **Alles hängt am normalen Scrollen.** Es gibt kein Scroll-Kapern und keine Autoplay-Animation.
  - Desktop: Der Bildbereich bleibt stehen, während man weiterscrollt.
  - Mobil: Das Bild füllt den Bildschirm unter der Kopfzeile, die Texte stehen davor.
- **Texte und Anruf-Knöpfe sind sofort da** und nie von der Animation abhängig.
- **Fallbacks:**
  - Ohne JavaScript erscheint der volle Raum als ruhiges Standbild.
  - Bei „Bewegung reduzieren“ gibt es keine Kamerafahrt, die Zustände folgen nur dem Scrollen.
  - Masken laufen in Safari über `-webkit-mask-image`.
- **Gewicht:** Bis zum Ladeereignis werden nur das erste Bild und die Seite geladen (Desktop ca. 330 KB, Mobil ca. 400 KB). Die beiden Folgebilder lädt das Skript danach nach (ca. 300 bis 400 KB, je nach Bildschirm).
- **Kennzeichnung:** Unten rechts im Bild steht dezent „Visualisierung“. Der Alt-Text beginnt mit „Visualisierung:“. Die Bilder werden nirgends als ReEntOpti-Projekt bezeichnet.

## 3. Verwendete Assets

| Datei | Inhalt | Herkunft | Status |
|---|---|---|---|
| `szene-voll-{800,1200,1672}.webp` | Raum voll | KI-generiert, von Beatrice am 10.12.2026 geliefert (Original 1672×941 PNG) | verwendet |
| `szene-halb-…` | Raum halb geräumt | wie oben | verwendet |
| `szene-leer-…` | Raum leer | wie oben | verwendet |
| `objekt-stuhl-{480,800}.webp` | Stuhl freigestellt | wie oben (1254×1254) | verwendet |
| `objekt-buecher-…` | Bücher, Schatulle, Taschenuhr | wie oben | verwendet |
| `objekt-kartons-…` | Kartons | wie oben | verwendet |

Hinweis: Die Freisteller haben einen einfarbigen Studiohintergrund und keine Transparenz. Sie stehen deshalb als Studiokacheln und nicht frei im Raum.

**Rechte:** Bitte bestätigen, dass die Bilder nach den Nutzungsbedingungen des verwendeten Bildgenerators kommerziell genutzt werden dürfen. Sie sind illustrative Gestaltungselemente und keine ReEntOpti-Referenzen.

## 4. Benötigte Assets für die nächste Qualitätsstufe (noch nicht vorhanden)

Die jetzige Umsetzung holt aus drei Standbildern das Maximum heraus. Für eine wirklich durchgehende Kamerafahrt, bei der Möbel sichtbar hinausgetragen werden statt sich aufzulösen, fehlt Material.

1. **Höhere Auflösung der drei Raumzustände**
   - Format: 3840×2160 (16:9), WebP/AVIF oder PNG als Master
   - Perspektive identisch zu den gelieferten Bildern
   - Grund: Auf großen und Retina-Bildschirmen werden die jetzigen 1672 px hochskaliert und wirken leicht weich.
2. **Hochformat-Fassung für Mobil**
   - Format: 1290×2796 (ca. 9:19,5), alle drei Zustände
   - Gleiche Szene, Bildmitte zwischen Fenster und Stuhl
   - Grund: Mobil wird heute ein Ausschnitt von ca. 28 % der Bildbreite gezeigt.
3. **Gerenderte Bildsequenz der Kamerafahrt** (Ideal)
   - Blender Cycles, Unreal oder V-Ray
   - Inhalt: 120 bis 180 Einzelbilder, Fahrt vom vollen zum leeren Raum. Möbel werden nacheinander entfernt, Licht und Staub in der Sonne verändern sich. Leichte Tiefenschärfe, Brennweite ca. 35 mm, Kamerahöhe ca. 1,40 m.
   - Ausgabe: JPG/WebP-Einzelbilder 1920×1080 für Desktop und 1080×1920 für Mobil, zusätzlich als H.264/AV1-Video für Browser ohne Bildsequenz
   - Einsatz: ersetzt die drei Ebenen 1:1, die Scroll-Steuerung bleibt.
4. **Alternativ dazu: 3D-Szene für eigene Renderings**
   - Benötigt wird ein Altbauzimmer mit Fischgrätparkett, Sprossenfenster, Heizkörper und Stuck.
   - Modelle (GLB/FBX, PBR-Texturen 2K–4K): Kommode/Vertiko aus Nussbaum, Sessel mit Gobelinbezug, Stuhl mit geschnitzter Lehne, Perserteppich, Stehlampe, Goldrahmen-Bilder, Wellpapp-Kartons, Bücher.
   - Beleuchtung: HDRI Morgenlicht. Rechtmäßig beschaffbar, zum Beispiel aus Poly Haven (CC0) oder lizenzierten Modellbibliotheken.
5. **Echte Fotos von ReEntOpti** (bleibt der wichtigste Wunsch): ein echter Raum vor und nach einer Räumung aus derselben Perspektive, mit Erlaubnis der Auftraggeber. Damit könnte der Film-Hero später echte Arbeit zeigen.

## 5. Durchgeführte Tests (10.12.2026, Chrome headless lokal)

| Test | Ergebnis |
|---|---|
| axe-core, alle Seiten, 390 und 1440 px | 0 Befunde |
| Nu HTML Checker, alle Seiten | 0 Fehler |
| Eigenes Prüfskript | 0 Fehler |
| Menü, Regler, Lightbox (Tastatur) | in Ordnung |
| Überlauf 320 bis 1440 px | kein Seitenüberlauf (zwei bekannte, harmlose Elementmeldungen wie bisher) |
| Sichtprüfung Scrollverlauf | 1440, 1920, 1024 und 390 px in mehreren Scrollpositionen |
| Ohne JavaScript, mit „Bewegung reduzieren“ | geprüft, Texte vollständig, Bild ruhig |
| Ladegewicht bis Ladeereignis | ca. 330 KB Desktop, ca. 400 KB Mobil, CLS ≤ 0,005 |

**Nicht getestet:** echtes Safari (macOS/iOS), echte Android-Geräte und Screenreader. Die Maskentechnik ist in Safari unterstützt, wurde aber hier nicht auf einem Apple-Gerät geprüft.
