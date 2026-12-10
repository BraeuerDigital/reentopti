# ReEntOpti – Neukonzept „Raum für das, was kommt“

Abschlussdokumentation zum Briefing „Give the brand a soul“. Stand: 09.12.2026.
Entwicklungsversion: https://braeuerdigital.github.io/reentopti/ · www.reentopti.de, DNS und Hosting wurden nicht angefasst.
Sicherung vor dem Umbau: Branch `backup/vor-neukonzept-seele-2026-12-09` (Stand `41ffbab`).

> **Update 10.12.2026:** Der CSS-3D-Raum (Abschnitt 3) wurde auf Kundenwunsch vollständig durch einen fotorealistischen Film-Hero ersetzt. Siehe [`HERO-FOTOREALISTISCH.md`](HERO-FOTOREALISTISCH.md).

---

## 1. Kreatives Leitkonzept

**„Raum für das, was kommt. Mit Respekt für das, was war.“**

Eine Räumung ist kein Abriss, sondern ein Übergang: Ein Raum voller Dinge mit Geschichte wird mit Ruhe gesichtet, das Wertvolle wird bewertet und weitergegeben, und am Ende steht ein heller, freier Raum. Die Website erzählt genau diesen Ablauf, und zwar in vier Schritten: **Sichten, Bewerten, Verwerten, Raum schaffen**.

Die Gestaltung setzt auf Material und Wärme statt auf Technik: Leinen, Papier, Karton, Holz, Stein und gedämpfte Grüntöne. Dazu kommt eine redaktionelle Typografie, nämlich die Serifenschrift Fraunces (auch kursiv) für Überschriften und Nunito Sans für den Text. Die Website soll sich anfühlen wie ein sorgfältig geführtes Unternehmen, das zuhört und anpackt, und nicht wie eine Container-Firma.

**Farben**
- Leinen #F2EDE3, Papier #FAF7F1, Kreide #FDFCF9, Karton #E8DAC2, Stein #E3E1DA
- Moos #4C6948, Tanne #2C3D31 (Buttons, Fußbereich), Umbra #2E2A24 (Text)
- Ziegel #9E5137 nur für das Kaufhaus, Schiefer #45555A für Gewerbe
- Logo-Grün #469646 bleibt unverändert als Akzent

## 2. Begründung

- **Seele statt Technik:** Beatrice mochte am Moodbild die Ruhe trotz Fülle und die vielen Grün- und Brauntöne. Die Palette greift genau das auf, aber als flache, ruhige Flächen ohne gezeichnete Requisiten. Requisiten wurden in Runde 3 abgelehnt.
- **Ablauf als Erzählung:** Die Zielgruppe (Angehörige, Erben, Eigentümer, Betriebe) ist oft in einer belastenden Lage. Der Ablauf von „voll“ zu „frei“ nimmt die Angst vor dem Unbekannten, ohne große Versprechen zu machen.
- **Drei Nuancen:** Privat ist warm (Moos und Karton), Gewerbe ist sachlich (Schiefer, gerade Kanten, keine gedrehten Abzüge) und das Kaufhaus ist lebendig (Ziegel, Fundstücke). So erkennt jeder Besucher seinen Bereich, ohne dass die Marke zerfällt.
- **Vertrauen durch Belegbares:** Es gibt nur echte Fotos, einen einzigen belegten Vorher-Nachher-Vergleich, keine erfundenen Zahlen und kein Gründungsjahr. Die Formulierung „seit vielen Jahren“ wurde entfernt, weil sie für den neuen Inhaber nicht belegt ist.
- **Beibehalten aus dem Feedback:**
  - Original-Logo und Logo-Grün
  - kompakte Schriftgrößen
  - keine Nummerierungen und keine Bildunterschriften
  - Telefonnummer nur auf Kontakt, Impressum und Datenschutz, sonst der fixierte Button „Jetzt anrufen“
  - Umbruch nach Doppelpunkt und vor Nebensätzen, „Bad Saulgau“ nie getrennt
  - weiche Trennung langer Wörter in Überschriften
  - keine Unterstreichungen
  - mobil 3er-Karten
  - 3D-Kompass mit Bewegung auf jeder Seite

## 3. 3D-Erlebnisse

| Element | Wo | Technik | Fallback |
|---|---|---|---|
| **Der Raum** – isometrischer 3D-Raum mit Fenster, Tür, Teppich, Schrank, Kommode, Sessel, Kisten und Kartons. Beim Scrollen leert er sich in vier Stufen (Sichten → Bewerten mit Wert-Anhängern → Verwerten → heller, leerer Raum). | Startseite (Hero mit Scrollgeschichte), Über uns (leerer Raum im Kopfbereich) | Reines HTML/CSS 3D (`preserve-3d`, Quader aus sechs Flächen), erzeugt in `tools/room3d.py`, Stufen per `assets/js/main.js`. Keine Bibliothek, kein WebGL, keine zusätzlichen Downloads. | Desktop: klebender Abschnitt mit Scrollfortschritt. Mobil: Fortschritt aus der Position des Raums, verkleinert und ohne Überlauf. Bei reduzierter Bewegung und ohne JavaScript erscheint der Raum ruhig im Ausgangszustand mit lesbaren Schritten. Für Screenreader ausgeblendet (`aria-hidden`), die Schritte stehen als Liste im Text. |
| **Das Angebot** – ein Papierbeleg „Ihr Angebot“, der den Aufbau Leistung minus Wertverrechnung zeigt, ohne Beträge. Er neigt sich beim Scrollen leicht. | Startseite (Wert-Abschnitt), Wertverrechnung (Kopfbereich) | CSS-Transform mit Scrollwert | Ohne Bewegung statisch, als Notiz für Screenreader beschriftet |
| **Kompass** – 3D-SVG mit Einpendel-Bewegung (bestehend) | Einladung zum Anruf am Ende jeder Seite | SVG und CSS | Bei reduzierter Bewegung ruhig |

Die Elemente sind bewusst hochwertig und zurückhaltend gestaltet, mit echten Materialfarben (Karton, Holz, Stoff) und ohne Comic-Look.

## 4. Entfernte Bilder

- **Büro- bzw. Teamfoto mit dem früheren Inhaber:** Es ist nicht mehr auf der Website und nicht mehr im Bildordner (bereits beim Relaunch entfernt). Es wird kein Ersatz-Porträt erzeugt.
- **Abstellkammer → Betonraum als Vorher-Nachher:** Es gibt kein Paar mehr. Die Abstellkammer steht in der Galerie bei „Wohnräume“, der Betonraum bei „Keller & Außenbereiche“, also getrennt.
- **Dunkle oder unruhige Kopfbilder:** Der Betonraum ist nicht mehr Kopfbild der Entrümpelung. Dort steht jetzt der Garten im Herbst.
- **Mehrfachnutzung reduziert:**
  - Die Startseite zeigt keine Fotostreifen mehr. Der 3D-Raum trägt den Hero.
  - Auf der Wertverrechnung steht der Beleg nur noch einmal.
  - Auf Haushaltsauflösung und Nachlass ersetzen Text-Notizen die wiederholten Fotos.
  - Auf der Leistungsübersicht steht im Begleittext kein Foto mehr.
  - Auf dem Kaufhaus ist die Zeile „Im Profil – TOP Zufriedenheit“ entfernt.

## 5. Neu eingesetzte Bilder und Herkunft

- **Keine neuen Fotos und keine KI-Bilder.** Alle Fotos stammen wie bisher aus dem Bildbestand des Kunden (bisherige Website).
- Das KI-Inspirationsbild aus dem Briefing wurde **nicht** verwendet, sondern nur als Stimmungsvorlage für die Farben.
- Neu sind ausschließlich **gestaltete Motive** (der 3D-Raum, der Angebotsbeleg und der Kompass). Sie sind als Illustration erkennbar und geben sich nicht als Firmenfoto aus.
- **Bildsprache je Leistung**, ein Leitbild pro Leistung:

| Leistung | Leitbild |
|---|---|
| Entrümpelung | Garten im Herbst |
| Haushaltsauflösung | Retro-Raum |
| Nachlassverwertung | Bibliothek |
| Antiquitäten-Ankauf | Sammlung |
| Schlüssel-Service | Leerer Raum |
| Betriebsauflösung | Autowerkstatt |
| Verwertung & Entsorgung | Hof mit Metall |
| Wertverrechnung | Leere Halle |

## 6. Benötigte Kundenaufnahmen

1. **Schnäppchenkaufhaus** innen und außen: Verkaufsfläche, Eingang, typische Fundstücke, gern bei Tageslicht.
2. **Andreas Jaschinski** bei der Arbeit oder als Porträt, nur echt und nur mit seiner Zustimmung.
3. **Eigene Räume, Fahrzeuge oder Lager** (falls vorhanden), damit die Firma greifbar wird.
4. **Helle, geräumte Innenräume nach einer Auflösung** (mit Erlaubnis der Auftraggeber, ohne persönliche Gegenstände). Sie sind der stärkste Beleg für „Raum schaffen“.
5. **Echte Vorher-Nachher-Paare** aus derselben Perspektive.
6. Detailaufnahmen beim Bewerten (Hände, Lupe, Porzellan, Werkzeug) für Ankauf und Nachlass.

## 7. Überarbeitete Unterseiten

**Alle 17 Seiten** wurden neu aus `tools/build.py` erzeugt, mit neuem Kopf, Fuß, Designsystem und der Einladung mit Kompass.

- **Startseite:**
  - Scrollgeschichte mit 3D-Raum
  - „Ihre Situation“ mit fünf Anlässen
  - Leistungsregister für Privat und Gewerbe
  - Wert-Abschnitt mit Beleg
  - Praxisbeleg (Hof vorher und nachher)
  - Haltung (Diskret, Respektvoll, Klar, Fair)
  - Kaufhaus
  - Häufige Fragen
  - Einladung
- **Leistungsseiten** (Entrümpelung, Haushalt, Nachlass, Antiquitäten, Schlüssel-Service, Betrieb, Verwertung & Entsorgung, Wertverrechnung):
  - je ein eigenes Leitbild
  - Ablauf als verbundene Punkte ohne Nummern
  - verwandte Leistungen
  - Bereichsfarbe für Gewerbe
- **Schnäppchenkaufhaus:** Ziegel-Nuance, Abzug im Kopfbereich, keine Profil-Siegel
- **Über uns:** leerer 3D-Raum im Kopfbereich, Texte ohne „seit vielen Jahren“, Inhaber Andreas Jaschinski
- **Projekte:** Galerie neu gruppiert, kein unbelegter Vergleich
- **Leistungen, Kontakt, Impressum, Datenschutz, 404:** neues Layout, Inhalte unverändert

## 8. Durchgeführte Tests (09.12.2026, lokal mit Chrome headless)

| Test | Ergebnis |
|---|---|
| axe-core (WCAG 2.1 AA), alle Seiten, 390 px und 1440 px | 0 Befunde |
| Nu HTML Checker (vnu), alle Seiten | 0 Fehler |
| Eigenes Prüfskript (Überschriftenfolge, Alt-Texte, Links, Meta, JSON-LD, bekannte Telefonnummern, verbotene Inhalte wie Formulare oder alter Inhaber) | 0 Fehler |
| Interaktion: Menü (Fokusfalle, Escape, inert), Vorher-Nachher-Regler per Tastatur, Lightbox | in Ordnung |
| Horizontaler Überlauf 320 bis 1440 px | kein Seitenüberlauf. Zwei bekannte, harmlose Elementmeldungen bleiben: der Griff des Vergleichsreglers und der leicht gedrehte Abzug im Kaufhaus-Kopf, der innerhalb des Kopfbereichs abgeschnitten wird. |
| Ladegewicht Startseite | ca. 312 KB beim ersten Laden, CLS 0 |
| Sichtprüfung | 3D-Stufen auf Desktop und Mobil, Überschriftenumbrüche bei 320 px |
| Textsuche | kein „Wolfgang“, kein Team-Foto, kein `<form>`, kein „seit vielen Jahren“. Die Telefonnummer steht sichtbar nur auf Kontakt, Impressum und Datenschutz. |

**Nicht getestet:** echte Geräte (iOS/Android), Screenreader (VoiceOver/NVDA) und Safari. Das steht weiter auf der Livegang-Liste.

## 9. Offene Kundeninfos

- Persönliche Worte von Andreas: Warum macht er das, was ist ihm wichtig? Damit würde „Über uns“ noch persönlicher. Bisher ist dort nichts erfunden.
- Bestätigungen:
  - 1.250 m² Verkaufsfläche
  - „Besichtigung und Angebot kostenlos“
  - Barzahlung beim Ankauf
  - Fax-Nummer
  - Postfach reentopti@web.de
- Freigabe der Referenzen und der Bilder `gewerbe-fassade` und `werkstatt-hubwagen`
- Klärung, ob Abstellkammer und Betonraum derselbe Raum sind (erst dann wieder als Vergleich)
- Original-Logo als Vektordatei
- Fotos laut Punkt 6

## 10. Livegang-Blocker

1. Rechtsform und Firmierung unter Andreas Jaschinski
2. Gewerbeanmeldung und Umsatzsteuer-ID
3. Versteigerererlaubnis nach § 34b GewO und zuständige Aufsichtsbehörde (unbestätigt, deshalb nicht genannt)
4. Weitere Erlaubnisse und Anzeigen prüfen: § 38 GewO, § 53 KrWG, WaffG, Pflichten nach dem Geldwäschegesetz (GwG) beim Ankauf
5. Hosting-Anbieter der Produktionswebsite für die Datenschutzerklärung („State“ ist nicht eingetragen, weil unbestätigt)
6. Datenschutz-Detailfragen (`BESTÄTIGEN`-Kommentare in `datenschutz.html`): Ausweisdaten beim Ankauf, Fotos bei Besichtigungen, Postfach
7. Inhaltliche Freigabe aller Texte durch Andreas Jaschinski
8. Test auf echten Geräten und mit Screenreader
9. Produktionsbuild `python3 tools/build.py --production` und Umzug nach `docs/LIVEGANG-CHECKLISTE.md`, nur nach ausdrücklicher Freigabe

Das Vorschaubild für soziale Netzwerke (`assets/img/og-image.jpg`) zeigt noch den alten Stil. Die Vorlage `tools/og-image.html` sollte vor dem Livegang neu gerendert werden.
