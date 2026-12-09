# ReEntOpti – Relaunch Dezember 2026

Interne Projektdokumentation von Bräuer.Digital. Stand: 09.12.2026.
Entwicklungsversion: https://braeuerdigital.github.io/reentopti/ · Kundenwebsite www.reentopti.de bleibt unverändert.

> **Hinweis:** Das Repository ist öffentlich. Diese Datei ist damit ebenfalls öffentlich einsehbar. Über `_config.yml` wird sie aber nicht auf der Entwicklungsversion veröffentlicht. Vertrauliche Kundendaten gehören nicht hierher.

**Sicherungsstand:** Der Stand vor dem Relaunch liegt im Branch `backup/vor-relaunch-2026-12-09` (Commit `0b97f18`). Den Stand vor dem Relaunch stellt man wieder her mit
`git checkout main && git reset --hard backup/vor-relaunch-2026-12-09 && git push --force-with-lease`. Das geht nur nach Absprache.
Ein zusätzliches Git-Tag ließ sich aus der Arbeitsumgebung nicht pushen. Der Proxy hat den Tag-Push abgelehnt, der Branch reicht als Sicherung aus.

---

## 1. Das neue Designkonzept: „Lager, Werkstatt, Fundstück“

Rückmeldung des Kunden: Die Website sah zu sehr nach IT-Unternehmen aus. Der Relaunch setzt deshalb auf eine Bildsprache, die man aus dem echten Arbeitsalltag eines Auflösungs- und Verwertungsbetriebs kennt:

| Element | Umsetzung |
|---|---|
| Grundton | Warmes Papier (`#F5F0E6`) und Packpapier/Kraft (`#EBE3D3`) statt dunklem Anthrazit |
| Markenfarbe | Das dunkle Waldgrün `#275A2C` stammt direkt aus dem bestehenden Logo. Das bisherige Neongrün `#16973A` entfällt |
| Kaufhaus-Farbe | Ocker (`#D9A441` als Fläche, `#86580F` als Text) für Geschäftsbereich B |
| Hinweisfarbe | Stempel-Rot (`#A3361F`) für „Besuch nach Vereinbarung“ |
| Typografie | **Fraunces** (warme Antiqua mit Charakter, erinnert an Schilder, Etiketten und alte Kataloge) für Überschriften, **Source Sans 3** (humanistische, gut lesbare Grotesk) für Fließtext. Beide lokal eingebunden |
| Bilder | Echte Projektfotos als „Abzüge“ mit Papierrand, leichtem Schatten und handschriftlich anmutender Bildunterschrift, teilweise leicht gedreht wie auf einer Pinnwand |
| Wegweiser | Auf der Startseite zwei Schilder in Pfeilform: grün „Räumen & Verwerten“, ocker „Stöbern & Kaufen“. Sie sind bewusst unterschiedlich groß und keine identischen Karten |
| Kassenbuch-Listen | Leistungen als nummerierte Inventarliste mit Doppellinie statt Kachel-Raster |
| Beleg | Die Wertverrechnung wird als Quittung erklärt: Räumung, minus Anrechnung, ergibt den individuellen Preis. Beträge sind bewusst nicht eingetragen |
| Etiketten & Stempel | Hängeetiketten für Ankaufsgegenstände, ein Stempel für den Kaufhausbesuch |
| Logo | Das bestehende Logo (grünes €/C-Zeichen mit **Re**cycling, **Ent**sorgung, **Opti**mierung) wurde aus der Kundenvorlage als Vektorgrafik nachgezeichnet (`assets/img/logo.svg`, Negativversion für den Footer). Skript: `tools/make_logo.py` |

## 2. Warum diese gestalterischen Entscheidungen

- **Gegen IT-Ästhetik:** Entfernt wurden das dunkle Interface, der animierte 3D-Partikelring im Hero (`cycle.js`), Neon-Akzente, Zähler-Animationen, 3D-Neigeeffekte auf Karten, Koordinaten-Spielereien und die technisch wirkenden Schriften Inter und Heros Condensed.
- **Bodenständig & hochwertig:** Papier, Serifenschrift, Fotoabzüge und Stempel sind Materialien aus der Branche: Lager, Inventar, Antiquitäten, Kaufhaus. Sie wirken etabliert, ohne altmodisch zu sein.
- **Menschlich & vertrauenswürdig:** Ruhige Typografie, viel Weißraum, klare Sprache, keine erfundenen Zahlen. Die Werte (Diskretion, Pietät, klare Absprachen, Fairness) stehen als Text da und nicht als Icon-Kacheln.
- **Zwei Zielgruppen sofort erkennbar:** Grün steht für Dienstleistung, Ocker für Kaufhaus. Diese Farbcodierung zieht sich durch Topbar, Navigation (ocker Punkt bei „Kaufhaus“), Wegweiser, Seitenbereiche, Buttons und Footer.
- **Barrierefreiheit von Anfang an:** Alle Farbkombinationen erreichen mindestens AA (siehe Abschnitt 7).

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
| `schnaeppchenkaufhaus.html` | B | Eigene Gestaltung in Ocker; „Besuch nach Vereinbarung“ als Stempel; Sortiment; Besuchsablauf; Kleinanzeigen-Profil mit belegbaren Vertrauensmerkmalen; Kauf-CTAs statt Entrümpelungs-CTA |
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
- Logo als SVG (13 KB), Favicon als SVG mit PNG-Fallbacks, neues `og-image.jpg` (1200 × 630).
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

## 7. Durchgeführte Tests und Ergebnisse (09.12.2026)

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
| Farbkontraste (rechnerisch) | Text auf Papier 14,7:1 · Grau-Text 6,8:1 · Grün auf Papier 7,2:1 · Weiß auf Grün 7,2:1 · Ocker-Text 5,4:1 · Stempel-Rot 6,0:1 · Schwarz auf Ocker 7,4:1 |
| Mobiles Menü | öffnet per Tastatur, Fokus springt ins Menü, Hintergrund `inert`, Escape schließt, Fokus kehrt zurück |
| Untermenü Desktop | per Tab erreichbar und sichtbar, Fokusrahmen sichtbar |
| Vorher/Nachher-Regler | per Pfeiltaste bedienbar |
| Großansicht (Projekte) | öffnet, Pfeiltasten blättern, Bild lädt, Escape schließt, Fokus kehrt zurück |
| Horizontaler Überlauf und defekte Bilder bei 320, 390, 768, 1024, 1440, 1920, 2560 px | keiner |
| `prefers-reduced-motion` und deaktiviertes JavaScript | Inhalte sofort sichtbar |
| Ladegewicht beim ersten Aufruf | Startseite ca. 350 KB / 13 Anfragen; CLS 0,000 |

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
20. **Logo:** Die Vektorfassung wurde aus einem Bildschirmfoto nachgezeichnet. Bitte die Original-Logodatei (Vektor) beim Kunden anfordern und die nachgezeichnete Fassung ersetzen oder abgleichen.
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
