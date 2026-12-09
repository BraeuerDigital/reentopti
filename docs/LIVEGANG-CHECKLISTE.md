# ReEntOpti – Checkliste für Livegang und Domainumzug

Stand: 09.12.2026. Nichts davon ist bisher ausgeführt worden. Domain, DNS und Hosting bleiben unverändert, bis der Kunde ausdrücklich freigibt.

## A. Bestandsaufnahme vorab (nur lesen, nichts ändern)
- [ ] Anbieter klären: Laut Kunde wird reentopti.de über „State“ verwaltet bzw. gehostet. Genaue Firma, Vertrag, Laufzeit und Kündigungsfristen bestätigen. **Keine Kündigung ohne Freigabe.**
- [ ] Domainverwaltung (Registrar) und Webhosting getrennt erfassen. Das können verschiedene Anbieter sein.
- [ ] Zugang zur DNS-Verwaltung sicherstellen (Login, 2FA, Ansprechpartner).
- [ ] Alle bestehenden DNS-Einträge exportieren bzw. abfotografieren: A/AAAA, CNAME, **MX**, **SPF (TXT)**, **DKIM**, **DMARC**, sonstige TXT (z. B. Verifizierungen), TTL.
- [ ] E-Mail klären: Läuft Mail über die Domain (z. B. info@reentopti.de) oder nur über reentopti@web.de? MX-Einträge dürfen beim Umzug **nicht** verloren gehen.
- [ ] Alle URLs der bisherigen Website auflisten (bekannt: `/`, `antiquitaeten-ankauf.html`, `entruempelungen.html`, `hauhaltsaufloesungen.html`, `nachlassverwertungen.html`, `betriebsaufloesungen.html`, `sonderaufgaben.html`, `schnaeppchenkaufhaus.html`, `impressum.html`, `sitemap.html`). Zusätzlich in der Search Console nach weiteren URLs suchen.
- [ ] Prüfen, ob die alte Website eingebettete YouTube-Videos oder andere Drittinhalte hatte. Die neue Website hat keine.

## B. Hosting-Entscheidung
- [ ] Ziel-Hosting festlegen: bestehender Anbieter (Upload per FTP/SFTP), GitHub Pages mit eigener Domain oder ein anderer statischer Host.
- [ ] Bei GitHub Pages: Datei `CNAME` mit `www.reentopti.de` anlegen, im Repo „Enforce HTTPS“ aktivieren, Apex-Domain per A/AAAA-Einträgen auf GitHub zeigen lassen (aktuelle IPs aus der GitHub-Dokumentation).
- [ ] Datenschutzerklärung Abschnitt 3 auf den **tatsächlichen** Hosting-Anbieter anpassen (Name, Anschrift, Drittlandübermittlung, Logfiles). Domainverwaltung allein ist kein Hosting.
- [ ] Für den Fall eines Wechsels zu einem anderen Anbieter: Auftragsverarbeitungsvertrag (AVV) abschließen.

## C. Produktionsbuild
- [ ] `python3 tools/build.py --production` ausführen. Danach steht in allen Seiten `index, follow`.
- [ ] Prüfen: Canonical-URLs, `og:url`, Sitemap, robots.txt und JSON-LD zeigen auf `https://www.reentopti.de/`.
- [ ] `404.html` verweist im Produktionsbuild auf `/`.
- [ ] Nur die Website-Dateien hochladen, **nicht** `docs/`, `tools/`, `README.md`, `_config.yml`, `.git`.
- [ ] Offene `BESTÄTIGEN`- und `LIVEGANG-BLOCKER`-Kommentare im Quelltext sind erledigt (`grep -n "BESTÄTIGEN\|LIVEGANG" *.html`).

## D. Weiterleitungen und HTTPS
- [ ] HTTPS-Zertifikat für `reentopti.de` **und** `www.reentopti.de` aktiv.
- [ ] 301-Weiterleitung `http://` → `https://`.
- [ ] 301-Weiterleitung `https://reentopti.de/` → `https://www.reentopti.de/` (www ist die kanonische Variante).
- [ ] 301-Weiterleitungen für umbenannte alte URLs. Bei Apache zum Beispiel:
  ```apache
  RewriteEngine On
  RewriteCond %{HTTPS} off [OR]
  RewriteCond %{HTTP_HOST} ^reentopti\.de$ [NC]
  RewriteRule ^(.*)$ https://www.reentopti.de/$1 [R=301,L]
  Redirect 301 /hauhaltsaufloesungen.html https://www.reentopti.de/haushaltsaufloesungen.html
  Redirect 301 /sonderaufgaben.html https://www.reentopti.de/leistungen.html#sonderaufgaben
  Redirect 301 /sitemap.html https://www.reentopti.de/
  ErrorDocument 404 /404.html
  ```
  Ohne serverseitige Weiterleitungen (z. B. auf GitHub Pages) übernehmen die vorhandenen Weiterleitungsseiten mit `meta refresh` und Canonical diese Aufgabe.
- [ ] Alle weiteren in Schritt A gefundenen alten URLs zuordnen.

## E. DNS-Umstellung (erst nach Freigabe)
- [ ] TTL der betroffenen Einträge 24–48 h vorher auf 300 s senken.
- [ ] Nur die Web-Einträge (A/AAAA/CNAME) ändern. **MX, SPF, DKIM und DMARC unverändert lassen.**
- [ ] Nach der Umstellung prüfen: Website über beide Hostnamen erreichbar, Zertifikat gültig, E-Mail-Versand und -Empfang funktionieren.

## F. Suchmaschinen
- [ ] Google Search Console: Domain-Property `reentopti.de` per DNS-TXT verifizieren.
- [ ] `https://www.reentopti.de/sitemap.xml` einreichen.
- [ ] Indexierung der wichtigsten Seiten anfragen, Crawling-Fehler und 404 in den ersten Wochen beobachten.
- [ ] Optional Bing Webmaster Tools (Import aus der Search Console).
- [ ] Google-Unternehmensprofil (falls vorhanden): Inhaber, Website-URL, Öffnungszeiten auf „nach Vereinbarung“ abgleichen. Keine erfundenen Zeiten eintragen.
- [ ] Entwicklungsversion auf GitHub Pages: bleibt `noindex` oder wird nach dem Livegang abgeschaltet bzw. auf die Domain umgeleitet, damit keine doppelte Indexierung entsteht.

## G. Abschlussprüfung nach dem Livegang
- [ ] Alle Seiten laden, keine defekten Links oder Bilder.
- [ ] Teilen-Vorschau (Open Graph) mit einem Debugger prüfen.
- [ ] Rich-Results-Test für die strukturierten Daten.
- [ ] Impressum und Datenschutzerklärung entsprechen dem Produktionsstand (Hosting, Stand-Datum).
- [ ] Altes Hosting erst nach erfolgreicher Prüfung und **mit Freigabe des Kunden** kündigen.
