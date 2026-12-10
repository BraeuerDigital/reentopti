# ReEntOpti – Website

Statische Website für ReEntOpti, Bad Saulgau. Entwicklungsversion: https://braeuerdigital.github.io/reentopti/

## Seiten erzeugen
Alle HTML-Seiten, `sitemap.xml`, `robots.txt`, `llms.txt` und `site.webmanifest` entstehen aus `tools/build.py`. Bitte keine generierten HTML-Dateien direkt bearbeiten.

```bash
python3 tools/build.py               # Entwicklungsversion (alle Seiten noindex)
python3 tools/build.py --production  # Livefassung für www.reentopti.de (indexierbar)
```

Weitere Werkzeuge:
- `tools/make_logo.py` erzeugt aus `tools/logo-original-kunde.png` das Logo (`assets/img/logo.webp`, `logo.png`, `logo-negativ.webp`) und die Favicons. Benötigt Pillow.
- Schriften: Fraunces (Überschriften) und Nunito Sans (Grundschrift), beide OFL, lokal unter `assets/fonts/`.
- Film-Hero der Startseite: drei deckungsgleiche Raumvisualisierungen `assets/img/szene-*.webp`, Übergang per Maske, Kamerafahrt und Licht (`assets/js/main.js`, Abschnitt Film-Hero). Bildquelle und Bedarf: `docs/HERO-FOTOREALISTISCH.md`.
- `tools/og-image.html` ist die Vorlage für das Teilen-Vorschaubild `assets/img/og-image.jpg` (Screenshot mit 1200 × 630 px).

## Dokumentation
- `docs/RELAUNCH-2026-12.md`: Designkonzept, Änderungen, Tests, offene Prüfpunkte
- `docs/LIVEGANG-CHECKLISTE.md`: Domainumzug und Livegang

Der Sicherungsstand vor dem Relaunch liegt im Branch `backup/vor-relaunch-2026-12-09`.
