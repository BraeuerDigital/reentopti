# ReEntOpti – Relaunch Dezember 2026

Interne Projektdokumentation von Bräuer.Digital. Stand: 09.12.2026.
Entwicklungsversion: https://braeuerdigital.github.io/reentopti/ · Kundenwebsite www.reentopti.de bleibt unverändert.

> **Hinweis:** Das Repository ist öffentlich. Diese Datei ist damit ebenfalls öffentlich einsehbar. Über `_config.yml` wird sie aber nicht auf der Entwicklungsversion veröffentlicht. Vertrauliche Kundendaten gehören nicht hierher.

**Sicherungsstand:** Der Stand vor dem Relaunch liegt im Branch `backup/vor-relaunch-2026-12-09` (Commit `0b97f18`). Den Stand vor dem Relaunch stellt man wieder her mit
`git checkout main && git reset --hard backup/vor-relaunch-2026-12-09 && git push --force-with-lease`. Das geht nur nach Absprache.
Ein zusätzliches Git-Tag ließ sich aus der Arbeitsumgebung nicht pushen. Der Proxy hat den Tag-Push abgelehnt, der Branch reicht als Sicherung aus.

---

## 0b. Aktuell: Neukonzept „Raum für das, was kommt“ (09.12.2026)

Vollständige Dokumentation in [`NEUKONZEPT-SEELE.md`](NEUKONZEPT-SEELE.md). Die folgenden Abschnitte beschreiben frühere Stände.

## 0a. Überarbeitung 6 „Seele“ (09.12.2026)

Stimmung des Moodbilds (Salbeiwand im Seitenlicht, Patina-Grün, Holz, Ziegel, Beton) ohne gezeichnete Requisiten:

| Bereich | Umsetzung |
|---|---|
| Flächen | Kalkputz #EEEEE4, Salbeiwand #DCDFCE mit warmem Seitenlicht (Verlauf von links), Beton #D6D3C9, Karten auf Papier #FAF8F2 |
| Dunkle Flächen | Patina-Grün #33483A (Wert-Abschnitt, „Alle Leistungen“), dunkles Holz #2E261F (Fußbereich, Bänder) |
| Schrift | Lora (Überschriften, warm, ruhig) und Nunito Sans (Grundschrift, Buttons, Navigation), keine Versalien mehr in Buttons/Navigation |
| Buttons | dunkles Logogrün #2A632D (Kontrast 7:1), Logogrün #469646 bleibt Akzent |
| Fotos | gemeinsamer warmer Lichtlook (Filter + Seitenlicht-Verlauf + weiche Vignette) |
| Erhalten | Logo, kompakte Größen, 3er-Karten mobil, Umbruchregeln, keine Unterstreichungen, 3D-Kompass mit Bewegung |

Backup vorher: Branch `backup/vor-runde-6-seele`.

## 0. Aktuelles Konzept „Werkhalle“ (Überarbeitung 5, 09.12.2026)

Auf Wunsch der Kundin ein komplett neues Konzept. Geblieben ist nur das Original-Logo. Inhalte, rechtliche Vorgaben, echte Fotos, keine Nummerierungen und Bildunterschriften, Telefonnummer nur auf Kontakt/Impressum/Datenschutz und der fixierte Button „Jetzt anrufen“ gelten weiter. Die Abschnitte 1 und 2 beschreiben frühere Runden und sind durch diese Tabelle überholt.

| Element | Umsetzung |
|---|---|
| Idee | Bodenständig wie eine Werkhalle, hochwertig wie ein guter Katalog: große, kräftige Schlagzeilen, viel Ruhe, echte Fotos als Bildstreifen und Kacheln |
| Typografie (bis Runde 5) | **Barlow Condensed** (kräftige Schmalschrift, verwandt mit der Logo-Schrift) für Überschriften, Navigation und Buttons, **Barlow** für Fließtext. Lokal eingebunden (OFL), Fraunces und Source Sans entfernt |
| Farben | Kalk `#F5F3EE`, Stein `#ECE8E0`, Mooreiche `#1F1B17` für dunkle Bänder und Footer, Logo-Grün `#469646` als Akzent (kleine Schrift `#2A632D`), Messing `#C49A55` für das Schnäppchenkaufhaus, Kontaktband in dunklem Logo-Grün |
| Startseite | Große Schlagzeile in Versalien, daneben Text und Buttons, darunter ein Streifen aus drei echten Fotos und ein dunkles Band mit Einsatzgebiet. Zwei Wege als Karten mit Foto. Leistungen als Bildkacheln. Wertverrechnung auf dunklem Band |
| Fotos | Einheitliche, leicht warme Bildanmutung per CSS-Filter (Sättigung, Kontrast), keine Bearbeitung der Originaldateien |
| Bewegung | Schlagzeilen-Zeilen gleiten aus einer Maske, Fotos öffnen sich von oben nach unten mit leichtem Zoom, Abschnitte und Kacheln blenden beim Scrollen gestaffelt ein, Kacheln zoomen beim Darüberfahren. Keine Dauerbewegung. Bei „Bewegung reduzieren“ alles aus |
| Kontraste | Fließtext 6,3:1, Grün-Text 6,5:1, Messing-Text 5,6:1, Text auf Mooreiche 9,7:1, Weiß auf dunklem Logo-Grün 7,2:1. Buttons in 1,35rem fett (großer Text) |

## 1. Das Designkonzept: „Bodenständig, hochwertig, authentisch, handwerklich, vertrauenswürdig“

Stand nach der zweiten Feedbackrunde (09.12.2026). Vorlage war ein Stimmungsbild der Kundin: salbeigrüne Wand, alte Holztüren, Backstein, Betonboden, weiches Licht mit Schatten. Daraus wurde ein ruhiges, räumliches Erscheinungsbild abgeleitet.

| Element | Umsetzung |
|---|---|
| Markenfarbe | **`#469646` exakt aus dem Original-Logo** (Wortmarke „ReEntOpti“). Für kleine Schrift derselbe Farbton dunkler (`#2F6E31`), auf dunklen Flächen heller (`#9CCB92`) |
| Flächen | Kalkputz `#EFECE4`, Salbei-Wand `#E3E4D8` mit weichem Lichtverlauf, Beton `#DCD8CF`, dunkles Werkstatt-Grün-Schwarz `#22261F` |
| Kaufhaus (Bereich B) | Backstein/Ziegel `#A24E30` mit hellem Ziegelton `#EEDFD3` und Holzbraun `#7C4F30` für Text |
| Raum und Tiefe | Deutlich größere Abschnittsabstände, mehrstufige weiche Schatten auf Fotos und Karten, Lichtverläufe auf den Wandflächen, überlappende Fotos im Hero |
| Größen | Nach Feedbackrunde 3 insgesamt kompakter: Grundgröße 93,75 % (Nutzereinstellungen im Browser bleiben wirksam), kleinere Überschriften und Abschnittsabstände. Button-Schrift bleibt bei 18,75 px fett, damit Weiß auf Logo-Grün die WCAG-Großtext-Regel erfüllt |
| Typografie | **Fraunces** für Überschriften, **Source Sans 3** für Fließtext, beide lokal eingebunden |
| Bilder | Echte Projektfotos ohne Bildunterschriften, als hochwertige Abzüge mit Schatten |
| Listen | Leistungen, Abläufe und Werte ohne Nummerierung |
| Anrufen | Telefonnummer nicht mehr im Fließtext, Header, Footer und auf „Über uns“. Stattdessen ein **fixierter Button „Jetzt anrufen“** unten rechts auf allen Seiten sowie „Jetzt anrufen“-Buttons. Die Nummer steht ausgeschrieben nur noch auf Kontakt, Impressum, Datenschutz und in den strukturierten Daten |
| Logo | **Original-Logo der Kundin** (Wortmarke mit schwarzem Balken und „Recycling \| Entsorgung \| Optimierung“) aus der gelieferten Vorlage freigestellt: `assets/img/logo.webp`/`logo.png`, Negativ-Fassung für den dunklen Footer, Favicons aus dem „R“. Skript: `tools/make_logo.py`. Die nachgezeichnete €/C-Variante der ersten Runde ist entfernt |

## 2. Warum diese gestalterischen Entscheidungen

- **Gegen IT-Ästhetik:** Kein dunkles Interface, keine Neon-Akzente, keine Animationen mit Technik-Anmutung.
- **Bodenständig und handwerklich:** Putz, Salbei, Beton, Backstein und Holz sind die Materialien, in denen ReEntOpti tatsächlich arbeitet: Häuser, Keller, Werkstätten, Lagerhallen.
- **Hochwertig:** Viel Raum, wenige Elemente pro Abschnitt, weiche Schatten statt harter Rahmen.
- **Authentisch und vertrauenswürdig:** Original-Logo, echte Fotos, keine erfundenen Zahlen. Die Werte (Diskretion, Pietät, klare Absprachen, Fairness) stehen als Text da.
- **Zwei Zielgruppen sofort erkennbar:** Grün für Dienstleistung, Ziegel für das Kaufhaus.
- **Barrierefreiheit:** Alle Textfarben erreichen AA. Weiß auf Original-Grün (3,7:1) wird nur für große, fette Button-Schrift verwendet (WCAG-Großtext-Regel, 3:1).

## 3. Überarbeitete Seiten

Alle Seiten werden mit `python3 tools/build.py` aus gemeinsamen Bausteinen erzeugt und haben dadurch ein einheitliches Design.

| Seite | Bereich | Wesentliche Änderungen |
|---|---|---|
| `index.html` | beide | Neuer Hero mit Fotocollage, Wegweiser A/B, Leistungsliste, Wertverrechnung (Beleg), Werte, verifizierter Vorher/Nachher-Vergleich + Referenzen, Schlüssel-Service, Kaufhaus-Bereich mit „Besuch nach Vereinbarung“, Einsatzgebiet, FAQ |
| `leistungen.html` | A | Gruppiert nach „Privatpersonen, Angehörige, Erben“ / „Unternehmen, Handwerk, Gewerbe“ / Grundsatz Wertverrechnung; Sonderaufgaben; Einsatzgebiet; Hinweis zum Kaufhaus |
| `entruempelungen.html` | A | Neu getextet; Abstellraum-Bild nur noch als Einzelbild |
| `haushaltsaufloesungen.html` | A | Ohne Versteigerungs-/Auktionator-Aussagen |
| `nachlassverwertungen.html` | A | Pietät und Diskretion im Vordergrund; ohne Auktionator |
| `betriebsaufloesungen.html` | A | Referenzen; der Vorher/Nachher-Vergleich wurde hierher verschoben und steht nur noch dort, wo er passt |
| `antiquitaeten-ankauf.html` | A | Klar als **Ankauf** (Kunde verkauft) gekennzeichnet; Querverweis „Sie möchten kaufen? → Kaufhaus“ |
| `recycling-entsorgung.html` | A | Umbenannt in „Verwertung & Entsorgung“ (URL bleibt) |
| `wertverrechnung.html` | A | **Neu.** Erklärt Nutzen, Ablauf, Grenzen (keine Gratis- oder Auszahlungsversprechen) |
| `schluessel-service.html` | A | **Neu.** Zielgruppen, Ablauf, ausdrücklicher Hinweis auf Absprache, Beauftragung und Legitimation |
| `schnaeppchenkaufhaus.html` | B | Eigene Gestaltung in Ziegel; „Besuch nach Vereinbarung“ als Hinweis-Marke; Sortiment; Besuchsablauf; Kleinanzeigen-Profil mit belegbaren Vertrauensmerkmalen; Kauf-CTAs statt Entrümpelungs-CTA |
| `projekte.html` | A | Nur noch ein verifizierter Vergleich; Galerie nach Wohnräume / Gewerbe / Außenbereiche; zugängliche Großansicht |
| `ueber-uns.html` | beide | Inhaber Andreas Jaschinski; kein Personenfoto; Namensbedeutung; Werte; zwei Geschäftsbereiche |
| `kontakt.html` | beide | Ohne Formular; Visitenkarte mit Telefon, Mobil, E-Mail, Fax, Anschrift, Anfahrt; Terminvereinbarung; getrennte Hinweise A/B; FAQ |
| `impressum.html` | – | Inhaber aktualisiert; keine ungeprüften Steuer- und Erlaubnisangaben |
| `datenschutz.html` | – | An tatsächliche Funktionen angepasst (siehe Abschnitt 4 und 5) |
| `404.html` | – | Neues Design |
| `hauhaltsaufloesungen.html`, `sitemap.html`, `sonderaufgaben.html` | – | Weiterleitungsseiten für alte URLs der bisherigen Kundenwebsite |

## 4. Entfernte Funktionen und Inhalte

- **Inhaberwechsel:** „Wolfgang Jaschinski“ ist aus allen Seiten, Footern, Seitentiteln, JSON-LD (`founder`), `llms.txt` und Alt-Texten entfernt. Neu steht überall „Inhaber Andreas Jaschinski“. Persönliche Qualifikationen des früheren Inhabers wurden **nicht** übertragen.
- **Foto des früheren Inhabers** (Büro, Wolfgang J. stehend, Frau sitzend): `team-sm/md/lg.webp` gelöscht, alle Verweise entfernt. Das Social-Media-Vorschaubild `og-image.jpg` enthielt das Foto ebenfalls und wurde neu erstellt (Vorlage `tools/og-image.html`).
- **Auktionator/Versteigerer:** Alle Aussagen, Hero-Belege („Vom Fachmann – Zugelassener Auktionator“), Fakten-Chips, FAQ-Antworten, das Siegel „Auktionator zugelassen“, `jobTitle` und `knowsAbout: Versteigerung` in JSON-LD sowie „Einschätzung, ob sich eine Versteigerung lohnt“ wurden entfernt. Versteigerung wird nicht mehr als Leistung angeboten.
- **Kontaktformular** vollständig entfernt: Felder, Validierung, mailto-Anfragegenerator, `?thema=`-Vorauswahl, Erfolgs- und Fehlermeldungen, Formular-CSS, alle Buttons „Anfrage stellen“ mit Verweis auf `#anfrage`, Abschnitt 5.2 der Datenschutzerklärung.
- **Corona-Bezug** beim Schlüssel-Service: Er ist auf der neuen Website nicht mehr vorhanden. Der Ablauf „Schlüssel in den Briefkasten werfen“ wurde neutral formuliert („Übergabe individuell vereinbart“).
- **Steuerdaten** des früheren Inhabers (USt-ID DE 203 910 816) aus Impressum und JSON-LD entfernt.
- **Vorher/Nachher Abstellkammer → Betonraum** als direkter Vergleich entfernt (siehe Abschnitt 8). Beide Bilder werden nur noch einzeln gezeigt.
- **Ankaufsbeispiele „Säbel, Dolche, Helme, Pickelhauben“** entfernt, bis waffenrechtlich geklärt ist, ob sie angeboten werden dürfen (siehe Abschnitt 8).
- Alte Designbestandteile: `assets/js/cycle.js`, Inter- und Heros-Schriften, alte Wortmarken-Logos (`logo-dark`, `logo-full-*`), Cursor-Bildvorschau, Tilt-Effekte, Zähler, Parallax, Galerie-Filter.

## 5. Technische Optimierungen

- Rein statische Website, keine Frameworks, kein Build-Tool außer `tools/build.py` (Python 3, ohne Abhängigkeiten).
- JavaScript auf etwa 100 Zeilen reduziert: mobiles Menü, dezente Einblendung, Vergleichsregler, Großansicht. Ohne JavaScript bleibt alles lesbar und bedienbar.
- Schriften als subsettete WOFF2-Dateien (ca. 170 KB gesamt, zwei davon vorab geladen), ohne Drittanbieter.
- Responsive Bilder (`srcset` 560/900/1440 px, WebP), `loading="lazy"` unterhalb des sichtbaren Bereichs, feste Breite und Höhe gegen Layoutverschiebungen.
- Original-Logo als WebP (ca. 45 KB) mit PNG-Fallback, Favicons als PNG, neues `og-image.jpg` (1200 × 630) im neuen Design.
- `prefers-reduced-motion` schaltet alle Bewegungen ab.
- **Domainumzug vorbereitet:** Alle internen Pfade sind relativ. Canonical-URLs, `og:url`, Sitemap, robots.txt und JSON-LD zeigen auf `https://www.reentopti.de/`.
- **Schutz vor doppelter Indexierung:** `python3 tools/build.py` erzeugt die Entwicklungsversion mit `noindex, nofollow` auf allen Seiten. `python3 tools/build.py --production` erzeugt die indexierbare Livefassung.
- `_config.yml` schließt `docs/`, `tools/` und `README.md` von der GitHub-Pages-Veröffentlichung aus.

## 6. SEO- und GEO-Optimierungen

- Individuelle Seitentitel und Meta-Descriptions mit den Suchbegriffen Entrümpelung, Haushaltsauflösung, Nachlassverwertung, Betriebsauflösung, Antiquitäten-Ankauf, Wertverrechnung, Schnäppchenkaufhaus und Bad Saulgau, ohne Keyword-Stuffing.
- Genau eine H1 pro Seite und eine lückenlose Überschriftenhierarchie (automatisch geprüft).
- Semantisches HTML: `header`, `nav`, `main`, `footer`, `address`, Brotkrumen-Navigation, `details`-FAQ.
- **Strukturierte Daten (JSON-LD):** `LocalBusiness` mit Adresse, Telefon, Fax, E-Mail, `sameAs` Kleinanzeigen, `employee` Andreas Jaschinski (Inhaber) und `department` `Store` „Schnäppchenkaufhaus“ (Beschreibung: Besuch nach Vereinbarung, **keine** erfundenen Öffnungszeiten). Dazu `WebSite`, `WebPage`, `Service` je Leistung, `BreadcrumbList`, `FAQPage`, `ContactPage` und `ItemList`. Alle Angaben entsprechen den sichtbaren Inhalten.
- Bewusst **nicht** gesetzt: `openingHours`, `aggregateRating`/`review`, `areaServed` mit erfundenen Regionen, `geo`-Koordinaten, `vatID`, `founder`.
- Einsatzgebiet mit dem vorgegebenen Satz auf Startseite, Kontakt, Leistungsübersicht, Leistungsseiten, FAQ (auch als JSON-LD), im Footer und in den Meta-Descriptions. Es gibt keinen Kilometerradius, keine „deutschlandweit“-Aussage und keine Standortseiten.
- `llms.txt` für KI-gestützte Suchsysteme neu geschrieben: zwei Geschäftsbereiche, Inhaber, Hinweise zu Wertverrechnung und Schlüssel-Service.
- Sitemap mit allen 16 indexierbaren Seiten. Interne Verlinkung zwischen verwandten Leistungen, A↔B-Querverweise (Ankauf ↔ Kaufhaus).

## 7. Durchgeführte Tests und Ergebnisse (09.12.2026, nach Feedbackrunde 2 wiederholt)

Alle Tests liefen lokal gegen einen statischen Server. Werkzeuge: Chrome (headless), Nu HTML Checker (vnu.jar), axe-core 4 und eigene Prüfskripte.

| Test | Ergebnis |
|---|---|
| HTML-Validierung (Nu HTML Checker), alle 20 HTML-Dateien | 0 Fehler |
| CSS- und SVG-Validierung | 0 Fehler |
| Interne Links, Anker, Bilder, `srcset`-Dateien | 0 defekt |
| Telefon- und Mail-Links | nur `tel:+4975815371070`, `tel:+491711916049`, `mailto:reentopti@web.de` |
| JSON-LD auf allen Seiten | gültiges JSON |
| H1 und Überschriftenhierarchie | eine H1 pro Seite, keine Sprünge |
| Suche nach verbotenen Inhalten (Wolfgang, Auktionator, Versteiger…, team-Foto, Formular-Elemente, Corona, alte USt-ID, altes Grün, Google Fonts/Analytics, Öffnungszeiten) | 0 Treffer (Ausnahme: interner HTML-Kommentar im Impressum mit dem Hinweis auf § 34b GewO als offenen Prüfpunkt) |
| axe-core (WCAG 2.0/2.1/2.2 A+AA und Best Practices), 16 Seiten × Desktop 1440 px + Mobil 390 px | 0 Verstöße |
| Farbkontraste (rechnerisch) | Text auf Putz 13,4:1 · Grün-Text auf Putz 5,2:1 · Grün-Text auf Salbei 4,8:1 · Heller Text auf Dunkel 12,8:1 · Hellgrün auf Dunkel 8,3:1 · Weiß auf Ziegel 5,7:1 · Holzbraun auf hellem Ziegel 5,3:1 · Weiß auf Original-Grün 3,7:1 (nur große fette Schrift) |
| Mobiles Menü | öffnet per Tastatur, Fokus springt ins Menü, Hintergrund `inert`, Escape schließt, Fokus kehrt zurück |
| Untermenü Desktop | per Tab erreichbar und sichtbar, Fokusrahmen sichtbar |
| Vorher/Nachher-Regler | per Pfeiltaste bedienbar |
| Großansicht (Projekte) | öffnet, Pfeiltasten blättern, Bild lädt, Escape schließt, Fokus kehrt zurück |
| Horizontaler Überlauf und defekte Bilder bei 320, 390, 768, 1024, 1440, 1920, 2560 px | keiner |
| `prefers-reduced-motion` und deaktiviertes JavaScript | Inhalte sofort sichtbar |
| Fixierter Anruf-Button | auf allen Seiten sichtbar, mobil und Desktop, verdeckt keine Inhalte |
| Sichtbare Nummerierungen, Bildunterschriften, Telefonnummer außerhalb Kontakt/Impressum/Datenschutz | 0 Treffer |
| Ladegewicht beim ersten Aufruf | Startseite ca. 330 KB / 10 Anfragen; CLS 0,000 |

**Nicht durchgeführt bzw. nicht möglich:** Tests auf echten iOS- und Android-Geräten und mit Screenreadern (VoiceOver, NVDA). Ladezeiten unter realen Netzbedingungen (Lighthouse/PageSpeed gegen die öffentliche URL) wurden nicht gemessen. Die externen Links (Kleinanzeigen, Google Maps, Datenschutzseiten) waren aus der Testumgebung nicht abrufbar und sind deshalb nur formal geprüft. Eine **vollständige, rechtlich belastbare Barrierefreiheit wird ausdrücklich nicht behauptet**. WCAG 2.2 AA war das technische Qualitätsziel und ist automatisiert geprüft.

## 8. Offene rechtliche und inhaltliche Prüfpunkte

### Livegang-Blocker (Impressum und Recht)
1. **Rechtsform** des Unternehmens unter Andreas Jaschinski (Einzelunternehmen? Firmierung?).
2. **Aktuelle Gewerbeanmeldung** auf Andreas Jaschinski (Datum, Umfang der angemeldeten Tätigkeiten).
3. **Umsatzsteuer-Identifikationsnummer** von Andreas Jaschinski (§ 27a UStG). Die alte USt-ID wurde bewusst nicht übernommen.
4. **Versteigerererlaubnis (§ 34b GewO)** für Andreas Jaschinski: Liegt sie vor? Falls ja: Erlaubnisbehörde ins Impressum aufnehmen und Leistung wieder ergänzen. Bis dahin keine Versteigerungsleistungen.
5. **Zuständige Aufsichtsbehörde** für erlaubnispflichtige Tätigkeiten.
6. **Weitere gewerberechtliche Pflichten prüfen** (nach unserem Kenntnisstand, ohne Rechtsberatung):
   - An- und Verkauf von Edelmetallen bzw. Altgold: überwachungsbedürftiges Gewerbe nach § 38 GewO; Pflichten nach dem Geldwäschegesetz bei Barzahlungen (Schwellenwerte für Edelmetalle beachten).
   - Sammeln und Befördern von Abfällen: Anzeigepflicht nach § 53 KrWG.
   - Ankauf und Verkauf von Hieb- und Stoßwaffen (Säbel, Dolche): waffenrechtliche Erlaubnis (WaffG) prüfen. Diese Beispiele wurden deshalb entfernt.
   - Orden und Uniformen: Beim Weiterverkauf Kennzeichen verfassungswidriger Organisationen beachten (§ 86a StGB).
7. **Verbraucherstreitbeilegung:** Die Pflicht nach § 36 VSBG greift nur unter bestimmten Voraussetzungen (u. a. mehr als 10 Beschäftigte). Bitte bestätigen, ob sie zutrifft. Der Link zur EU-OS-Plattform ist seit 20.07.2025 nicht mehr erforderlich, weil die Plattform eingestellt wurde.
8. **Hosting-Anbieter der Produktionswebsite** für die Datenschutzerklärung (siehe Livegang-Checkliste). „State“ wurde nicht eingetragen.
9. **Datenschutz-Detailfragen** (als `BESTÄTIGEN`-Kommentare in `datenschutz.html`): Ausweisdaten beim Ankauf, Fotos bei Besichtigungen, Umgang mit gefundenen persönlichen Unterlagen, weitere Nutzung des Postfachs reentopti@web.de.

### Inhaltliche Prüfpunkte
10. **Vorher/Nachher „Abstellkammer → Betonraum“:** Raumidentität nicht belegbar. Im Vorher-Bild sieht man rechts einen Holztürrahmen und links eine Wand mit Holzplatte, im Nachher-Bild links eine weiße Türkante und oben rechts ein Fenster. Bildwinkel und Ausstattung passen nicht eindeutig zusammen. Deshalb gibt es diesen Vergleich nicht mehr. Bitte beim Kunden klären, ob beide Bilder denselben Raum zeigen. Erst dann wieder als Vergleich verwenden.
11. **Vorher/Nachher „Gewerbehof“** (Metallprofile → freier Hof): Derselbe Ort ist eindeutig belegt (identisches blaues Hallentor mit weißem Dreieck, gleiche Fassade, Fenster und „Büro“-Schild). Der Vergleich bleibt. Die Zuordnung zu einem konkreten Referenzprojekt ist **nicht** bekannt und wird deshalb nicht behauptet.
12. **Bild „Gewerbeobjekt“** (`gewerbe-fassade`): Auf der Fassade ist ein fremder Firmenname lesbar. Der Kunde muss bestätigen, dass die Veröffentlichung in Ordnung ist. Das Bild steht absichtlich nicht neben den Insolvenzreferenzen.
13. **Bild „Maschinen & Gerätschaften“** (`werkstatt-hubwagen`): Bitte bestätigen, ob es das Schnäppchenkaufhaus zeigt. Bisher ist es neutral beschriftet.
14. **1.250 m² Verkaufsfläche** (Angabe der bisherigen Website) ist weiter aktuell?
15. **„Besichtigung und Angebot kostenlos“** sowie **„Barzahlung beim Ankauf“** stammen aus den bisherigen Inhalten. Gelten sie unter dem neuen Inhaber weiter?
16. **Referenzen** (Schlosserei nahe Schwäbisch Gmünd, Autohaus Singen, Wohnung/Sparkasse): Sie stammen aus der Unternehmenshistorie. Bitte Freigabe für die weitere Nennung bestätigen.
17. **Kleinanzeigen-Vertrauensmerkmale** („Aktiv seit 03.01.2015“, „TOP Zufriedenheit“, „Besonders freundlich“) wurden aus dem öffentlichen Profil (Abruf November 2026) übernommen. Vor dem Livegang erneut prüfen. Plattform-Logos oder -Siegel werden bewusst nicht verwendet.
18. **Fax 07581 537 10 71:** Ist die Nummer noch in Betrieb?
19. **Generationswechsel:** Die Website nennt den früheren Inhaber nicht. Bitte klären, ob „Familienunternehmen in zweiter Generation“ erwähnt werden soll.
20. **Logo:** Das Original-Logo wurde aus der gelieferten Bilddatei freigestellt. Für Druck und sehr große Darstellungen bitte zusätzlich die Original-Vektordatei beim Kunden anfordern.
21. **Bisheriger eBay-Shop / „virtueller Verkauf“** auf der alten Kaufhausseite: Ist das noch aktiv? Derzeit ist nur Kleinanzeigen verlinkt.

## 9. Benötigte Kundeninformationen (Kurzliste für das Kundengespräch)

- Rechtsform, Gewerbeanmeldung, USt-ID (Andreas Jaschinski)
- Erlaubnisse (§ 34b, § 38 GewO, § 53 KrWG, WaffG) und zuständige Behörden
- Anzahl der Beschäftigten (VSBG)
- Bestätigung von Fax, E-Mail-Postfach, 1.250 m², „kostenlos“, Barzahlung
- Freigabe der Referenzen und der Bilder (Gewerbeobjekt, Kaufhausbild)
- Klärung des Abstellkammer-Vergleichs
- Original-Logo als Vektordatei
- Wunschliste für neue Fotos: Kaufhaus innen und außen, Team bei der Arbeit, gern auch ein Porträt von Andreas Jaschinski (es wurde bewusst **kein** künstliches Porträt erstellt)
- Zugangsdaten bzw. Ansprechpartner für Domain, DNS, Hosting und E-Mail (siehe Checkliste)

## 10. Checkliste für den Domainumzug

Siehe [`LIVEGANG-CHECKLISTE.md`](LIVEGANG-CHECKLISTE.md).

## 11. Noch nicht erfüllte Voraussetzungen für den offiziellen Livegang

- [ ] Alle Livegang-Blocker aus Abschnitt 8 (Punkte 1–9) geklärt und im Impressum bzw. in der Datenschutzerklärung umgesetzt
- [ ] Produktions-Hosting festgelegt und in der Datenschutzerklärung eingetragen
- [ ] Inhaltliche Freigabe aller Texte durch Andreas Jaschinski
- [ ] Bildfreigaben (Punkte 10–13)
- [ ] Test auf echten Geräten und mit Screenreader
- [ ] Produktionsbuild `python3 tools/build.py --production` erzeugt und geprüft
- [ ] Domain-, DNS- und E-Mail-Migration nach Checkliste und **ausdrücklicher Freigabe des Kunden**
