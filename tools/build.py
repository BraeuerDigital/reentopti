#!/usr/bin/env python3
"""Erzeugt sämtliche Seiten der ReEntOpti-Website aus gemeinsamen Bausteinen.

Aufruf im Repo-Ordner:
  python3 tools/build.py               -> Entwicklungsversion (GitHub Pages): alle Seiten mit noindex
  python3 tools/build.py --production  -> Livegang auf www.reentopti.de: indexierbar

Gepflegt werden hier: Kopf, Navigation, Footer, alle Inhaltsseiten, Impressum, Datenschutz,
404, Weiterleitungsseiten, sitemap.xml, robots.txt, llms.txt und site.webmanifest.
Es gibt keine Abhängigkeiten außer Python 3.
"""
import json
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRODUCTION = "--production" in sys.argv
SITE = "https://www.reentopti.de/"          # endgültige Domain (Canonical, Sitemap, strukturierte Daten)
TODAY = date.today().isoformat()

# ---------------------------------------------------------------- Bestätigte Kontaktdaten (keine weiteren erfinden)
OWNER = "Andreas Jaschinski"
TEL, TEL_D = "+4975815371070", "07581 537 10 70"
MOB, MOB_D = "+491711916049", "0171 191 60 49"
FAX_D = "07581 537 10 71"
MAIL = "reentopti@web.de"
STREET, ZIP, CITY = "Moosheimer Straße 11", "88348", "Bad Saulgau"
KA = "https://www.kleinanzeigen.de/pro/reentopti"
MAPS = "https://www.google.com/maps/search/?api=1&query=ReEntOpti%2C+Moosheimer+Stra%C3%9Fe+11%2C+88348+Bad+Saulgau"

EINSATZ = ("Mit unserem Standort in Bad Saulgau sind wir regional und überregional für Sie im Einsatz. "
           "Auch weiter entfernte Aufträge übernehmen wir nach individueller Absprache. "
           "Kontaktieren Sie uns gerne, um die Möglichkeiten für Ihr Projekt zu besprechen.")
BESUCH = "Besuch nach Vereinbarung"

# ---------------------------------------------------------------- Bilder (Originalmaße)
IMG = {
    "abstellkammer": (1440, 1080), "autohaus-pylon": (1449, 1086), "autowerkstatt": (1448, 1086),
    "betonraum": (1440, 1080), "bibliothek": (1111, 1415), "garten-herbst": (1448, 1086),
    "garten-winter": (1448, 1086), "gewerbe-fassade": (1448, 1086), "halle-leer": (1460, 1078),
    "hof-metall": (1088, 1445), "hof-tor": (1088, 1445), "inspektion": (1448, 1086),
    "raum-leer": (1078, 1460), "retro-raum": (1448, 1086), "sammlung": (945, 1086),
    "werkstatt-hubwagen": (1448, 1086),
}
ALT = {
    "abstellkammer": "Vollgestellter Abstellraum mit Gartengeräten, Kisten, Säcken und Planen",
    "autohaus-pylon": "Mitarbeiter bauen auf einem Gewerbehof einen Werbepylon ab, im Hintergrund ein Lastwagen",
    "autowerkstatt": "Kfz-Werkstatt mit blauen Hebebühnen, Werkbänken und Werkzeugwagen",
    "betonraum": "Geräumter Kellerraum mit Betonwänden und leerem Boden",
    "bibliothek": "Wohnzimmer mit Bücherwand, grünen Ohrensesseln und Stehlampe vor der Auflösung",
    "garten-herbst": "Grundstück mit Rasenfläche, Stützmauer und kahlen Bäumen",
    "garten-winter": "Verwildertes, verschneites Grundstück mit Gestrüpp",
    "gewerbe-fassade": "Gewerbegebäude mit großen Hallentoren und Schaufenstern",
    "halle-leer": "Leer geräumte Halle mit rotem Fliesenboden",
    "hof-metall": "Gestapelte Metallprofile und Leitern im verschneiten Hof vor einem blauen Hallentor",
    "hof-tor": "Derselbe Hof nach der Räumung: freie Fläche vor dem blauen Hallentor",
    "inspektion": "Mitarbeiter in Schutzanzug und Atemschutzmaske sichtet ein altes Bücherregal",
    "raum-leer": "Leer geräumtes Zimmer mit hellem Teppichboden",
    "retro-raum": "Leer geräumter Raum mit Holzdecke und gemusterter Tapete",
    "sammlung": "Sammlerstücke: alte Puppen, Teddybär, Blechspielzeug, Zinnfiguren, Wandteller, Münzen und Ringe",
    "werkstatt-hubwagen": "Halle mit Palettenhubwagen, Kompressoren, Maschinen und einem antiken Holzschrank",
}


def img(name, sizes="(max-width: 900px) 92vw, 45vw", alt=None, lazy=True, cls=""):
    w, h = IMG[name]
    lg = min(w, 1440)
    srcset = f"assets/img/{name}-sm.webp 560w, assets/img/{name}-md.webp 900w, assets/img/{name}-lg.webp {lg}w"
    a = ALT[name] if alt is None else alt
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="assets/img/{name}-md.webp" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}"{load} alt="{a}">'


def scene(name, alt, lazy=True, cls=""):
    """Illustrative Raumvisualisierung (KI-Rendering, keine Kundenreferenz), 1672x941."""
    srcset = f"assets/img/{name}-800.webp 800w, assets/img/{name}-1200.webp 1200w, assets/img/{name}-1672.webp 1672w"
    if lazy:  # Folgebilder lädt main.js nach dem ersten Bild nach (spart Startgewicht)
        return (f'<img class="{cls}" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" '
                f'data-src="assets/img/{name}-1200.webp" data-srcset="{srcset}" data-sizes="(max-width: 980px) 250vw, 82vw" '
                f'width="1672" height="941" decoding="async" alt="{alt}">')
    return (f'<img class="{cls}" src="assets/img/{name}-1200.webp" srcset="{srcset}" sizes="(max-width: 980px) 250vw, 82vw" '
            f'width="1672" height="941" fetchpriority="high" decoding="async" alt="{alt}">')


def still(name, alt):
    """Freigestelltes Objekt (illustrative Produktaufnahme), 1254x1254."""
    return (f'<img src="assets/img/{name}-800.webp" srcset="assets/img/{name}-480.webp 480w, assets/img/{name}-800.webp 800w" '
            f'sizes="(max-width: 640px) 32vw, 26vw" width="1254" height="1254" loading="lazy" decoding="async" alt="{alt}">')


def print_fig(name, caption=None, sizes="(max-width: 900px) 92vw, 40vw", lazy=True, cls="", alt=None, ar=None):
    """Foto mit Tiefe. Sichtbare Bildbeschreibungen gibt es bewusst nicht mehr (caption wird ignoriert), der Alt-Text bleibt."""
    c = "photo" + (f" {cls}" if cls else "") + (" cover" if ar else "")
    st = f' style="--ar:{ar}"' if ar else ""
    return f'<figure class="{c}"{st}>{img(name, sizes, alt=alt, lazy=lazy)}</figure>'


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


ARR = icon("arrow")
EXT = icon("ext")

SPRITE = """  <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
    <symbol id="i-phone" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></symbol>
    <symbol id="i-arrow" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></symbol>
    <symbol id="i-ext" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M7 17 17 7M8 7h9v9"/></symbol>
    <symbol id="i-mail" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></g></symbol>
    <symbol id="i-pin" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></g></symbol>
    <symbol id="i-check" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="m5 12.5 4.5 4.5L19 7.5"/></symbol>
    <symbol id="i-cal" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4.5" width="18" height="16.5" rx="2"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/></g></symbol>
    <symbol id="i-left" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M15 18l-6-6 6-6"/></symbol>
    <symbol id="i-right" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/></symbol>
    <symbol id="i-close" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M6 6l12 12M18 6 6 18"/></symbol>
    <symbol id="i-keyhouse" viewBox="0 0 64 64"><g fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 29 32 9l24 20"/><path d="M14 24v31h36V24"/><circle cx="32" cy="34" r="5"/><path d="M30 38.5 28.5 47h7L34 38.5"/></g></symbol>
  </svg>"""

# ---------------------------------------------------------------- Informationsarchitektur
# Geschäftsbereich A – Dienstleistungen und Verwertungen
SERVICES = [
    dict(slug="entruempelungen", nav="Entrümpelungen", title="Entrümpelung", short="Wohnungen, Häuser, Keller, Dachböden und Grundstücke – auch schwierige Fälle", group="privat"),
    dict(slug="haushaltsaufloesungen", nav="Haushaltsauflösungen", title="Haushaltsauflösung", short="Vollständige Auflösung mit Bewertung und Wertverrechnung", group="privat"),
    dict(slug="nachlassverwertungen", nav="Nachlassverwertung", title="Nachlassverwertung", short="Für Erben und Angehörige – mit Pietät, Diskretion und Sorgfalt", group="privat"),
    dict(slug="antiquitaeten-ankauf", nav="Antiquitäten-Ankauf", title="Antiquitäten-Ankauf", short="Sie möchten verkaufen? Wir bewerten und kaufen an", group="privat"),
    dict(slug="schluessel-service", nav="Schlüssel-Service", title="Schlüssel-Service", short="Für Angehörige, Erben und Eigentümer, die nicht vor Ort sein können", group="privat"),
    dict(slug="betriebsaufloesungen", nav="Betriebsauflösungen", title="Betriebsauflösung", short="Handel, Handwerk und Industrie – Bewertung, Ankauf, Räumung", group="gewerbe"),
    dict(slug="recycling-entsorgung", nav="Verwertung &amp; Entsorgung", title="Verwertung &amp; Entsorgung", short="Erst verwerten, dann fachgerecht entsorgen", group="gewerbe"),
    dict(slug="wertverrechnung", nav="Wertverrechnung", title="Wertverrechnung", short="Verwertbares kann die Kosten Ihrer Auflösung senken", group="prinzip"),
]
SVC = {s["slug"]: s for s in SERVICES}
A_PAGES = [s["slug"] + ".html" for s in SERVICES] + ["leistungen.html"]


def strip(html):
    return re.sub(r"<[^>]+>", "", html).replace("&amp;", "&").replace("&nbsp;", " ").replace("&shy;", "").replace("­", "")


# ---------------------------------------------------------------- Strukturierte Daten
ADDRESS = {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": ZIP,
           "addressLocality": CITY, "addressRegion": "Baden-Württemberg", "addressCountry": "DE"}
BUSINESS = {
    "@type": "LocalBusiness",
    "@id": SITE + "#business",
    "name": "ReEntOpti",
    "alternateName": "ReEntOpti – Recycling | Entsorgung | Optimierung",
    "description": ("Entrümpelungen, Haushaltsauflösungen, Nachlassverwertungen und Betriebsauflösungen mit Wertverrechnung, "
                    "Antiquitäten-Ankauf, Schlüssel-Service sowie ein Schnäppchenkaufhaus (Besuch nach Vereinbarung). "
                    "Standort Bad Saulgau, regional und überregional nach individueller Absprache im Einsatz."),
    "url": SITE,
    "logo": SITE + "assets/img/logo.png",
    "image": SITE + "assets/img/og-image.jpg",
    "telephone": "+49 7581 5371070",
    "faxNumber": "+49 7581 5371071",
    "email": MAIL,
    "address": ADDRESS,
    "hasMap": MAPS,
    "sameAs": [KA],
    "employee": {"@type": "Person", "name": OWNER, "jobTitle": "Inhaber"},
    "knowsAbout": ["Entrümpelung", "Haushaltsauflösung", "Nachlassverwertung", "Betriebsauflösung",
                   "Antiquitäten-Ankauf", "Wertverrechnung", "Verwertung", "Entsorgung"],
    "department": {"@type": "Store", "@id": SITE + "schnaeppchenkaufhaus.html#store", "name": "ReEntOpti Schnäppchenkaufhaus",
                   "description": "Wechselndes Sortiment aus Verwertungen: Maschinen, Werkzeuge, Materialien, Antiquitäten und hochwertiger Trödel. Besuch nach Vereinbarung.",
                   "url": SITE + "schnaeppchenkaufhaus.html", "telephone": "+49 7581 5371070", "address": ADDRESS},
}


def jsonld(graph):
    return ('  <script type="application/ld+json">\n' +
            json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1) +
            "\n  </script>\n")


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}


def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": strip(n), "item": SITE + ("" if u == "./" else u)}
        for i, (u, n) in enumerate(trail)]}


def webpage_ld(path, title, desc):
    return {"@type": "WebPage", "@id": SITE + ("" if path == "index.html" else path) + "#webpage",
            "url": SITE + ("" if path == "index.html" else path), "name": strip(title), "description": strip(desc),
            "inLanguage": "de-DE", "isPartOf": {"@id": SITE + "#website"}, "about": {"@id": SITE + "#business"}}


# ---------------------------------------------------------------- Rahmen
def asset_v(rel):
    """Kurzer Inhalts-Hash, damit Browser nach einer Änderung sofort die neue Datei laden."""
    import hashlib
    return hashlib.sha1(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]


def head(title, desc, path, graph, body_cls=""):
    canon = SITE + ("" if path == "index.html" else path)
    robots = "index, follow, max-image-preview:large" if PRODUCTION else "noindex, nofollow"
    graph = [webpage_ld(path, title, desc)] + graph
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canon}">
  <meta name="robots" content="{robots}">
  <meta name="theme-color" content="#F2EDE3">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:site_name" content="ReEntOpti">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}assets/img/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="ReEntOpti – Entrümpelung, Verwertung und Schnäppchenkaufhaus in Bad Saulgau">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/icon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="assets/img/icon-180.png">
  <link rel="manifest" href="site.webmanifest">
  <link rel="preload" href="assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/nunito-sans-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/main.css?v={asset_v("assets/css/main.css")}">
  <script>document.documentElement.className='js'</script>
{jsonld(graph)}</head>
<body{f' class="{body_cls}"' if body_cls else ''}>
"""


def header(active):
    def cur(href):
        return ' aria-current="page"' if href == active else ""
    sub = "".join(f'<li><a href="{s["slug"]}.html"{cur(s["slug"] + ".html")}>{s["nav"]}</a></li>' for s in SERVICES)
    a_cur = ' class="is-current"' if active in A_PAGES and active != "antiquitaeten-ankauf.html" else ""
    if active == "leistungen.html":
        a_cur = ' aria-current="page"'
    mm_a = "".join(f'<li><a href="{s["slug"]}.html">{s["nav"]}</a></li>' for s in SERVICES)
    return f"""  <a class="skip-link" href="#main">Zum Inhalt springen</a>
{SPRITE}
  <header class="site-header" id="top">
    <div class="wrap bar">
      <a class="brand" href="./"><img src="assets/img/logo.webp" width="1173" height="418" alt="ReEntOpti – Recycling, Entsorgung, Optimierung – zur Startseite"></a>
      <nav class="nav" aria-label="Hauptnavigation">
        <ul>
          <li><a href="leistungen.html"{a_cur}>Räumen &amp; Verwerten</a>
            <div class="sub"><ul>{sub}<li class="sub-all"><a href="leistungen.html">Alle Leistungen im Überblick</a></li></ul></div></li>
          <li><a href="antiquitaeten-ankauf.html"{cur("antiquitaeten-ankauf.html")}>Ankauf</a></li>
          <li class="nav-kauf"><a href="schnaeppchenkaufhaus.html"{cur("schnaeppchenkaufhaus.html")}>Kaufhaus</a></li>
          <li><a href="projekte.html"{cur("projekte.html")}>Projekte</a></li>
          <li><a href="ueber-uns.html"{cur("ueber-uns.html")}>Über uns</a></li>
          <li><a href="kontakt.html"{cur("kontakt.html")}>Kontakt</a></li>
        </ul>
      </nav>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu"><i aria-hidden="true"></i><span class="menu-btn-label">Menü</span></button>
    </div>
  </header>
  <div class="mobile-menu" id="mobile-menu">
    <nav aria-label="Mobile Navigation">
      <h2>Räumen &amp; Verwerten</h2>
      <ul>{mm_a}<li><a href="leistungen.html">Alle Leistungen</a></li></ul>
      <h2>Stöbern &amp; Kaufen</h2>
      <ul><li class="mm-kauf"><a href="schnaeppchenkaufhaus.html">Schnäppchenkaufhaus</a></li></ul>
      <h2>Unternehmen</h2>
      <ul><li><a href="projekte.html">Projekte</a></li><li><a href="ueber-uns.html">Über uns</a></li><li><a href="kontakt.html">Kontakt</a></li></ul>
    </nav>
    <div class="mm-contact">
      <a class="btn" href="tel:{TEL}">{icon("phone")}Jetzt anrufen</a>
      <a class="btn btn-line" href="mailto:{MAIL}">{icon("mail")}E-Mail schreiben</a>
    </div>
  </div>
"""


def footer(kauf=False):
    svc = "".join(f'<li><a href="{s["slug"]}.html">{s["nav"]}</a></li>' for s in SERVICES)
    return f"""
  <footer class="site-footer on-dark">
    <div class="wrap">
      <div class="foot-grid">
        <div>
          <img class="foot-logo" src="assets/img/logo-negativ.webp" width="1173" height="418" loading="lazy" alt="ReEntOpti – Recycling, Entsorgung, Optimierung">
          <p class="foot-claim">Raum für das, was kommt. Mit Respekt für das, was war.</p>
          <p>Auflösungen, Verwertungen und besondere Fundstücke – mit Standort in Bad Saulgau, regional und überregional nach Absprache.</p>
        </div>
        <div>
          <h2>Räumen &amp; Verwerten</h2>
          <ul>{svc}</ul>
        </div>
        <div>
          <h2>Stöbern &amp; Kaufen</h2>
          <ul>
            <li><a href="schnaeppchenkaufhaus.html">Schnäppchenkaufhaus</a></li>
            <li class="foot-kauf">{BESUCH}</li>
            <li><a href="{KA}" rel="noopener">Aktuelle Angebote auf Kleinanzeigen<span class="sr-only"> (externe Website)</span> ↗</a></li>
          </ul>
          <h2 style="margin-top:2rem">Unternehmen</h2>
          <ul>
            <li><a href="ueber-uns.html">Über uns</a></li>
            <li><a href="projekte.html">Projekte</a></li>
            <li><a href="impressum.html">Impressum</a></li>
            <li><a href="datenschutz.html">Datenschutz</a></li>
          </ul>
        </div>
        <div>
          <h2>Kontakt</h2>
          <ul>
            <li><a href="tel:{TEL}">Jetzt anrufen</a></li>
            <li><a href="mailto:{MAIL}">E-Mail schreiben</a></li>
            <li><a href="kontakt.html">Alle Kontaktwege</a></li>
            <li>ReEntOpti<br>{STREET}<br>{ZIP} {CITY}</li>
            <li><a href="{MAPS}" rel="noopener">Route planen (Google Maps)<span class="sr-only">, externe Website</span> ↗</a></li>
            <li>Termine nach Vereinbarung</li>
          </ul>
        </div>
      </div>
      <div class="foot-bottom">
        <span>© {date.today().year} ReEntOpti · Inhaber {OWNER} · Bad Saulgau</span>
        <a href="#top">Nach oben ↑</a>
      </div>
    </div>
  </footer>
  <a class="callfab" href="tel:{TEL}"><span class="ring">{icon("phone")}</span>Jetzt anrufen</a>
"""


LIGHTBOX = f"""
  <dialog class="lightbox" id="lightbox" aria-label="Bildansicht">
    <div class="lb-top"><span class="lb-count sr-only" aria-live="polite"></span><button class="lb-btn lb-close" type="button" aria-label="Großansicht schließen">{icon("close")}</button></div>
    <div class="lb-stage">
      <button class="lb-btn lb-prev" type="button" aria-label="Vorheriges Bild">{icon("left")}</button>
      <img alt="" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7">
      <button class="lb-btn lb-next" type="button" aria-label="Nächstes Bild">{icon("right")}</button>
    </div>
  </dialog>
"""


def end(lightbox=False):
    return (LIGHTBOX if lightbox else "") + f'  <script src="assets/js/main.js?v={asset_v("assets/js/main.js")}" defer></script>\n</body>\n</html>\n'


def crumbs(trail):
    out = []
    for i, (u, n) in enumerate(trail):
        out.append(f'<li><span aria-current="page">{n}</span></li>' if i == len(trail) - 1 else f'<li><a href="{u}">{n}</a></li>')
    return f'<nav class="crumbs" aria-label="Brotkrumen"><ol>{"".join(out)}</ol></nav>'


def page_head(trail, kicker, h1, lead, image=None, caption=None, actions=None, extra="", visual=None):
    """Seitenkopf. image = echtes Foto als Abzug auf Papier; visual = eigenes Gestaltungselement (z. B. Beleg, Raum)."""
    if image:
        vis = f'<div class="ph-visual"><div class="print">{print_fig(image, None, "(max-width: 900px) 92vw, 40vw", lazy=False)}</div></div>'
    elif visual:
        vis = f'<div class="ph-visual ph-own">{visual}</div>'
    else:
        vis = ""
    act = f'<div class="actions">{actions}</div>' if actions else ""
    return f"""
    <section class="page-head" aria-labelledby="page-title">
      <div class="wrap page-head-grid{'' if vis else ' solo'}">
        <div>
          {crumbs(trail)}
          <p class="kicker">{kicker}</p>
          <h1 id="page-title">{h1}</h1>
          <p class="lead">{lead}</p>
          {extra}
          {act}
        </div>
        {vis}
      </div>
    </section>
"""


def a_actions(primary="Besichtigung vereinbaren"):
    return (f'<a class="btn" href="tel:{TEL}">{icon("phone")}Jetzt anrufen</a>'
            f'<a class="btn btn-line" href="kontakt.html">{primary}</a>')


def faq_block(items, title, sub="Ihre Frage ist nicht dabei? Rufen Sie an – wir nehmen uns Zeit für Sie.", bg="", kauf=False):
    det = "\n".join(f'<details><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>' for q, a in items)
    btn = ""
    return f"""
    <section class="sec {bg} faq" aria-labelledby="faq-title">
      <div class="wrap split">
        <div class="sticky">
          <p class="kicker">Häufige Fragen</p>
          <h2 id="faq-title">{title}</h2>
          <p class="muted">{sub}</p>
          <a class="btn {btn}" href="tel:{TEL}">{icon("phone")}Jetzt anrufen</a>
        </div>
        <div>
{det}
        </div>
      </div>
    </section>
"""


def steps(items, cls=""):
    cls = (cls + " flow-4").strip() if len(items) == 4 else cls
    return f'<ul class="flow {cls}">' + "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t, p in items) + "</ul>"


# Jede Leistung hat ein eigenes Leitbild (kein Foto für mehrere Leistungen)
TILE_IMG = {"entruempelungen": "garten-herbst", "haushaltsaufloesungen": "retro-raum", "nachlassverwertungen": "bibliothek",
            "antiquitaeten-ankauf": "sammlung", "schluessel-service": "raum-leer", "betriebsaufloesungen": "autowerkstatt",
            "recycling-entsorgung": "hof-metall", "wertverrechnung": "halle-leer"}


SHY = {"Haushaltsauflösung": "Haushalts&shy;auflösung", "Nachlassverwertung": "Nachlass&shy;verwertung",
       "Betriebsauflösung": "Betriebs&shy;auflösung", "Wertverrechnung": "Wert&shy;verrechnung",
       "Entrümpelung": "Entrüm&shy;pelung", "Antiquitäten-Ankauf": "Antiquitäten-&#8203;Ankauf",
       "Schlüssel-Service": "Schlüssel-&#8203;Service", "Verwertung &amp; Entsorgung": "Verwertung &amp; Entsorgung"}


def svc_list(items):
    """Leistungsregister: am Desktop eine ruhige, typografische Liste mit kleinem Leitbild,
    mobil kleine Karten (drei pro Reihe)."""
    out = []
    for s_ in items:
        out.append(f'<li><a href="{s_["slug"]}.html"><figure class="photo">{img(TILE_IMG[s_["slug"]], "(max-width: 640px) 30vw, 6rem", alt="")}</figure>'
                   f'<span class="t">{SHY.get(s_["title"], s_["title"])}</span><span class="d">{s_["short"]}</span>'
                   f'<span class="go" aria-hidden="true">{ARR}</span></a></li>')
    return '<ul class="svc">' + "".join(out) + "</ul>"


def tiles(items, all_tile=True):
    html = svc_list(items)
    if all_tile:
        html += f'<p style="margin-top:1.75rem"><a class="textlink" href="leistungen.html">Alle Leistungen im Überblick {ARR}</a></p>'
    return html


def ledger(items, numbered=False):
    return svc_list(items)


def related(exclude):
    items = [s for s in SERVICES if s["slug"] != exclude]
    return f"""
    <section class="sec bg-papier" aria-labelledby="more-title">
      <div class="wrap split wide-right">
        <div class="sticky">
          <p class="kicker">Räumen &amp; Verwerten</p>
          <h2 id="more-title">Weitere Leistungen</h2>
          <p class="muted">Oft greift das eine ins andere – etwa eine Haushaltsauflösung mit Antiquitäten-Ankauf und Wertverrechnung.</p>
        </div>
        {svc_list(items)}
      </div>
    </section>
"""


COMPASS_3D = '<svg class="reach-mark" viewBox="0 0 120 124" aria-hidden="true" focusable="false"><defs><linearGradient id="cp-rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9FD096"/><stop offset=".45" stop-color="#469646"/><stop offset="1" stop-color="#1D4620"/></linearGradient><linearGradient id="cp-rim-in" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1F4A22"/><stop offset="1" stop-color="#7DBA73"/></linearGradient><radialGradient id="cp-face" cx=".42" cy=".38" r=".7"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#F1EEE7"/><stop offset="1" stop-color="#D9D3C7"/></radialGradient><radialGradient id="cp-pin" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#F4E2BF"/><stop offset=".5" stop-color="#C49A55"/><stop offset="1" stop-color="#7A5826"/></radialGradient><radialGradient id="cp-stud" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#C6E6C0"/><stop offset=".55" stop-color="#469646"/><stop offset="1" stop-color="#1D4620"/></radialGradient><radialGradient id="cp-shadow" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#1F1B17" stop-opacity=".35"/><stop offset="1" stop-color="#1F1B17" stop-opacity="0"/></radialGradient><linearGradient id="cp-glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><ellipse cx="62" cy="114" rx="44" ry="7" fill="url(#cp-shadow)"/><circle cx="60" cy="60" r="51" fill="url(#cp-rim)"/><circle cx="60" cy="60" r="44.5" fill="url(#cp-rim-in)"/><circle cx="60" cy="60" r="42" fill="url(#cp-face)"/><g stroke="#2A632D" stroke-linecap="round"><line x1="60.0" y1="25.5" x2="60.0" y2="21.0" stroke-width="2.2"/><line x1="69.4" y1="24.7" x2="70.1" y2="22.3" stroke-width="1.3"/><line x1="78.2" y1="28.4" x2="79.5" y2="26.2" stroke-width="1.3"/><line x1="85.8" y1="34.2" x2="87.6" y2="32.4" stroke-width="1.3"/><line x1="91.6" y1="41.8" x2="93.8" y2="40.5" stroke-width="1.3"/><line x1="95.3" y1="50.6" x2="97.7" y2="49.9" stroke-width="1.3"/><line x1="94.5" y1="60.0" x2="99.0" y2="60.0" stroke-width="2.2"/><line x1="95.3" y1="69.4" x2="97.7" y2="70.1" stroke-width="1.3"/><line x1="91.6" y1="78.2" x2="93.8" y2="79.5" stroke-width="1.3"/><line x1="85.8" y1="85.8" x2="87.6" y2="87.6" stroke-width="1.3"/><line x1="78.2" y1="91.6" x2="79.5" y2="93.8" stroke-width="1.3"/><line x1="69.4" y1="95.3" x2="70.1" y2="97.7" stroke-width="1.3"/><line x1="60.0" y1="94.5" x2="60.0" y2="99.0" stroke-width="2.2"/><line x1="50.6" y1="95.3" x2="49.9" y2="97.7" stroke-width="1.3"/><line x1="41.8" y1="91.6" x2="40.5" y2="93.8" stroke-width="1.3"/><line x1="34.2" y1="85.8" x2="32.4" y2="87.6" stroke-width="1.3"/><line x1="28.4" y1="78.3" x2="26.2" y2="79.5" stroke-width="1.3"/><line x1="24.7" y1="69.4" x2="22.3" y2="70.1" stroke-width="1.3"/><line x1="25.5" y1="60.0" x2="21.0" y2="60.0" stroke-width="2.2"/><line x1="24.7" y1="50.6" x2="22.3" y2="49.9" stroke-width="1.3"/><line x1="28.4" y1="41.8" x2="26.2" y2="40.5" stroke-width="1.3"/><line x1="34.2" y1="34.2" x2="32.4" y2="32.4" stroke-width="1.3"/><line x1="41.7" y1="28.4" x2="40.5" y2="26.2" stroke-width="1.3"/><line x1="50.6" y1="24.7" x2="49.9" y2="22.3" stroke-width="1.3"/></g><g class="cp-needle"><path d="M62.5 22.5 71 62.5 62.5 102.5 54 62.5z" fill="#1F1B17" opacity=".16"/><path d="M60 20 52 60h8z" fill="#7DBA73"/><path d="M60 20 68 60h-8z" fill="#3B8A3C"/><path d="M52 60 60 100V60z" fill="#3A3530"/><path d="M68 60 60 100V60z" fill="#1F1B17"/></g><circle cx="60" cy="60" r="4.6" fill="url(#cp-pin)"/><circle cx="60.0" cy="13.0" r="3.2" fill="url(#cp-stud)"/><circle cx="107.0" cy="60.0" r="3.2" fill="url(#cp-stud)"/><circle cx="60.0" cy="107.0" r="3.2" fill="url(#cp-stud)"/><circle cx="13.0" cy="60.0" r="3.2" fill="url(#cp-stud)"/><path class="cp-glass" d="M24 52a37 37 0 0 1 60-29a42 42 0 0 0-60 29z" fill="url(#cp-glass)"/></svg>'


def invite(kauf=False, title=None, lead=None):
    """Ruhige Einladung zum Gespräch – Abschluss jeder Inhaltsseite, mit dem 3D-Kompass."""
    h = title or ("Etwas Bestimmtes gesucht? Fragen Sie einfach." if kauf else "Erzählen Sie uns von Ihrem Raum.")
    ld = lead or ("Ob Maschine, Werkzeug oder Antiquität: Fragen Sie nach dem aktuellen Bestand und vereinbaren Sie Ihren Besuch. " if kauf
                  else "Ein kurzes Gespräch klärt meist schon das Wichtigste – danach vereinbaren wir bei Bedarf eine Besichtigung, kostenlos und unverbindlich. ") + EINSATZ
    if kauf:
        btns = (f'<a class="btn" href="tel:{TEL}">{icon("phone")}Besuch vereinbaren</a>'
                f'<a class="btn btn-line" href="mailto:{MAIL}">{icon("mail")}Per E-Mail nachfragen</a>'
                f'<a class="btn btn-line" href="{KA}" rel="noopener">Zum Kleinanzeigen-Profil {EXT}<span class="sr-only">(externe Website)</span></a>')
    else:
        btns = (f'<a class="btn" href="tel:{TEL}">{icon("phone")}Jetzt anrufen</a>'
                f'<a class="btn btn-line" href="mailto:{MAIL}">{icon("mail")}Anfrage per E-Mail senden</a>')
    return f"""
    <section class="invite" aria-labelledby="invite-title">
      <div class="wrap invite-grid">
        {COMPASS_3D}
        <div>
          <p class="kicker">{"Schnäppchenkaufhaus · " + BESUCH if kauf else "Persönlich, nach Vereinbarung"}</p>
          <h2 id="invite-title">{h}</h2>
          <p class="lead">{ld}</p>
        </div>
        <div class="invite-side">
          {btns}
          <p>ReEntOpti · {STREET} · {ZIP} {CITY}</p>
        </div>
      </div>
    </section>
"""


def reach_block(compact=False, bg=""):
    return ""


RECEIPT = """<div class="receipt-stage"><div class="receipt" role="note" aria-label="Beispielhafter Aufbau eines Angebots mit Wertverrechnung, ohne Beträge">
            <p class="r-title">Ihr Angebot</p>
            <p class="r-sub">so ist es aufgebaut</p>
            <dl>
              <div class="r-row"><dt>Räumung &amp; Entsorgung</dt><dd>nach Aufwand</dd></div>
              <div class="r-row r-minus"><dt>Anrechnung verwertbarer Gegenstände</dt><dd>– nach Bewertung</dd></div>
              <div class="r-row r-total"><dt>Ihr individueller Preis</dt><dd>nach Besichtigung</dd></div>
            </dl>
            <p class="r-note">Beispielhafte Darstellung ohne Beträge. Ob eine Anrechnung möglich ist, klären wir bei der Besichtigung.</p>
          </div></div>"""


def compare(before, after, label, cap, sizes="(max-width: 900px) 92vw, 50vw"):
    w, h = IMG[before]
    return f"""<figure class="compare">
          <div class="ba" style="aspect-ratio:{w} / {h}">
            {img(before, sizes, alt="Vorher: " + ALT[before])}
            <div class="after">{img(after, sizes, alt="Nachher: " + ALT[after])}</div>
            <span class="handle" aria-hidden="true"></span>
            <span class="lbl l" aria-hidden="true">Vorher</span>
            <span class="lbl r" aria-hidden="true">Nachher</span>
            <input type="range" min="0" max="100" value="50" aria-label="Vorher-Nachher-Vergleich {label}. Pfeiltasten verschieben die Trennlinie: links zeigt mehr Nachher, rechts mehr Vorher.">
            <span class="focus-ring" aria-hidden="true"></span>
          </div>
        </figure>"""


HOF_CAP = ("<b>Gewerbehof:</b> vorher gelagerte Metallprofile und Leitern, nachher die freie Hoffläche. "
           "Beide Aufnahmen zeigen dasselbe blaue Hallentor.")


def cta_a(title=None):
    return invite(title=title)


def cta_b():
    return invite(kauf=True)


HEAD_COLON = re.compile(r"(<h[1-3][^>]*>)([^<]*?):\s+([^<]*</h[1-3]>)")
HEAD_COMMA = re.compile(r"(<h[12][^>]*>)((?:[^<,]|<br>)*?),\s+((?:das|was|dann|vorher|wird|ist|nach|sondern|ohne|wir)\b[^<]*</h[12]>)")
HEAD_ORT_END = re.compile(r"(<h[1-3][^>]*>)([^<]*?)\s+Bad Saulgau(</h[1-3]>)")
HEAD_ORT = re.compile(r"(<h[1-3][^>]*>)([^<]*?)Bad Saulgau")


def write(name, html):
    # Kundenwunsch: in Überschriften nach dem Doppelpunkt immer neue Zeile
    html = HEAD_COLON.sub(r"\1\2:<br>\3", html)
    # Kundenwunsch: nach dem Komma eines Nebensatzes neue Zeile (keine Aufzählungen)
    html = HEAD_COMMA.sub(r"\1\2,<br>\3", html)
    # „Bad Saulgau“ nie trennen; am Ende einer Überschrift in eigene Zeile
    html = HEAD_ORT_END.sub(r"\1\2<br>Bad&nbsp;Saulgau\3", html)
    html = HEAD_ORT.sub(r"\1\2Bad&nbsp;Saulgau", html)
    # lange Komposita in Überschriften an Silbengrenzen trennbar (mobil)
    def _shy(m):
        t = m.group(2)
        for k, v in SHY.items():
            if "&shy;" in v and k in t:
                t = t.replace(k, v)
        return m.group(1) + t + m.group(3)
    html = re.sub(r"(<h[1-3][^>]*>)(.*?)(</h[1-3]>)", _shy, html, flags=re.S)
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("geschrieben:", name)


GEWERBE = {"betriebsaufloesungen.html", "recycling-entsorgung.html"}


def page(path, title, desc, graph, body, active=None, kauf=False, lightbox=False):
    cls = "bereich-kaufhaus" if kauf else ("bereich-gewerbe" if path in GEWERBE else "bereich-privat")
    html = head(title, desc, path, graph, cls)
    html += header(active or path)
    html += '  <main id="main">\n' + body + "  </main>\n"
    html += footer(kauf) + end(lightbox)
    write(path, html)


# ---------------------------------------------------------------- Wiederkehrende Inhalte
STD_STEPS = [
    ("Anruf oder E-Mail", "Sie schildern uns kurz Ihr Anliegen: Art und Ort des Objekts, ungefährer Umfang, gewünschter Zeitraum."),
    ("Besichtigung", "Wir sehen uns das Objekt vor Ort an und schätzen ein, welche Gegenstände verwertbar sind."),
    ("Angebot", "Sie erhalten ein nachvollziehbares Angebot. Verwertbares wird – wo möglich – angerechnet."),
    ("Räumung &amp; Übergabe", "Wir räumen nach Ihren Vorgaben, entsorgen fachgerecht und übergeben das Objekt besenrein."),
]
Q_EINSATZ = ("Sind Sie nur in Bad Saulgau tätig?",
             "Nein. " + EINSATZ)
Q_BESICHT = ("Was kostet die Besichtigung?",
             "Beratung, Besichtigung und Angebot sind bei uns kostenlos und unverbindlich.")
Q_WERT = ("Werden verwertbare Gegenstände angerechnet?",
          "Wenn verwertbare Gegenstände vorhanden sind, können sie im Angebot berücksichtigt werden und so die Kosten senken. "
          "Ob und in welcher Höhe das möglich ist, hängt vom Einzelfall ab und wird bei der Besichtigung eingeschätzt. "
          "Eine kostenlose Räumung oder eine Auszahlung können wir pauschal nicht zusagen.")


# ================================================================ STARTSEITE
def build_index():
    graph = [dict(BUSINESS), {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "ReEntOpti",
                              "inLanguage": "de-DE", "publisher": {"@id": SITE + "#business"}}]
    faqs = [Q_EINSATZ, Q_BESICHT, Q_WERT,
            ("Kann ich das Schnäppchenkaufhaus spontan besuchen?",
             "Der Besuch des Schnäppchenkaufhauses ist derzeit ausschließlich nach Vereinbarung möglich. Rufen Sie uns einfach an – wir stimmen gerne einen Termin mit Ihnen ab."),
            ("Muss ich bei der Räumung anwesend sein?",
             "Nicht zwingend. Mit unserem Schlüssel-Service können Räumungen nach individueller Absprache, Beauftragung und Prüfung Ihrer Berechtigung auch ohne Ihre Anwesenheit erfolgen.")]
    graph.append(faq_ld(faqs))
    privat = [s for s in SERVICES if s["group"] == "privat"]
    gew = [s for s in SERVICES if s["group"] == "gewerbe"]
    body = f"""
    <section class="cine" aria-labelledby="hero-title">
      <div class="cine-pin">
        <div class="cine-track"><div class="cine-frame"><div class="cine-media">
          <div class="cine-cam">
            {scene("szene-voll", "Visualisierung: Altbauzimmer im Morgenlicht mit Sessel, Kommode, Stuhl, Teppich, Bildern und Umzugskartons", lazy=False, cls="sz sz-voll")}
            {scene("szene-halb", "", cls="sz sz-halb")}
            {scene("szene-leer", "", cls="sz sz-leer")}
            <div class="cine-light" aria-hidden="true"></div>
          </div>
          <div class="cine-grade" aria-hidden="true"></div>
          <span class="cine-note">Visualisierung</span>
        </div>
        <ol class="story-steps" aria-label="So entsteht Raum">
            <li class="on"><b>Sichten</b><span>Wir sehen uns alles in Ruhe an.</span></li>
            <li><b>Bewerten</b><span>Was Wert hat, wird erkannt.</span></li>
            <li><b>Verwerten</b><span>Ankauf, Kaufhaus, Weitergabe.</span></li>
            <li><b>Raum schaffen</b><span>Besenrein, wie besprochen.</span></li>
          </ol>
        </div></div>
        <div class="wrap cine-copy">
          <div class="cine-text">
            <p class="kicker">Entrümpelung, Haushaltsauflösung &amp; Nachlass – aus Bad&nbsp;Saulgau</p>
            <h1 id="hero-title">Raum schaffen. <span class="l2">Werte erhalten.</span></h1>
            <p class="lead">Wir räumen Wohnungen, Häuser und Betriebe – ruhig, sorgfältig und so, wie wir es mit Ihnen besprechen. Was noch Wert hat, erkennen wir und können es im Angebot anrechnen.</p>
            <div class="actions">
              <a class="btn" href="tel:{TEL}">{icon("phone")}Jetzt anrufen</a>
              <a class="btn btn-line" href="kontakt.html">Besichtigung vereinbaren</a>
            </div>
            <p class="small muted cine-free">Beratung, Besichtigung und Angebot: kostenlos und unverbindlich.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="sec bg-papier keep" aria-labelledby="keep-title">
      <div class="wrap">
        <div class="keep-intro">
          <p class="kicker">Werte erhalten</p>
          <h2 id="keep-title">Nicht alles, was geht,<br><em>ist verloren.</em></h2>
          <p class="lead">Möbel mit Geschichte, Bücher, Uhren, Sammlerstücke: Wir sehen genau hin, bevor etwas den Raum verlässt. Was Wert hat, wird angekauft, im Schnäppchenkaufhaus weitergegeben oder im Angebot angerechnet.</p>
        </div>
        <ul class="keep-list">
          <li><a href="antiquitaeten-ankauf.html"><figure class="still">{still("objekt-stuhl", "Antiker Holzstuhl mit geschnitzter Lehne und gepolstertem Sitz")}</figure><b>Möbel mit Geschichte</b><span class="to">Antiquitäten-Ankauf {ARR}</span></a></li>
          <li><a href="nachlassverwertungen.html"><figure class="still">{still("objekt-buecher", "Alte ledergebundene Bücher, eine Holzschatulle und eine Taschenuhr")}</figure><b>Erinnerungen und Sammlungen</b><span class="to">Nachlassverwertung {ARR}</span></a></li>
          <li><a href="haushaltsaufloesungen.html"><figure class="still">{still("objekt-kartons", "Gestapelte Umzugskartons, einer geöffnet")}</figure><b>Ein ganzer Haushalt</b><span class="to">Haushaltsauflösung {ARR}</span></a></li>
        </ul>
      </div>
    </section>

    <section class="sec bg-papier" aria-labelledby="situ-title">
      <div class="wrap situ">
        <div class="situ-intro">
          <p class="kicker">Ihre Situation</p>
          <h2 id="situ-title">Manchmal geht es um eine Wohnung.<br><em>Oft um viel mehr.</em></h2>
          <p class="lead">Hinter jeder Räumung steht ein Anlass – ein Abschied, ein Umzug, ein Neuanfang oder ein Betrieb, der schließt. Wir hören zuerst zu und räumen erst, wenn alles besprochen ist.</p>
        </div>
        <ul class="sit">
          <li><a href="haushaltsaufloesungen.html"><h3>Ein Zuhause wird aufgelöst</h3><p>Nach einem Umzug oder einem Todesfall. Sagen Sie uns, was Sie behalten möchten – erst dann wird geräumt, und was noch Wert hat, wird angerechnet.</p><span class="to">Haushaltsauflösung {ARR}</span></a></li>
          <li><a href="nachlassverwertungen.html"><h3>Ein Nachlass wartet auf Entscheidungen</h3><p>Für Erben und Angehörige: diskret, mit Pietät und einer sachlichen Bewertung von Möbeln, Antiquitäten und Sammlungen.</p><span class="to">Nachlassverwertung {ARR}</span></a></li>
          <li><a href="entruempelungen.html"><h3>Es ist einfach zu viel geworden</h3><p>Keller, Dachboden, Garage, Wohnung oder Grundstück – auch schwierige Fälle. Wir trennen, was verwertet und was entsorgt wird.</p><span class="to">Entrümpelung {ARR}</span></a></li>
          <li><a href="betriebsaufloesungen.html"><h3>Ein Betrieb schließt</h3><p>Vom Warenlager bis zur Produktionsstätte – auch bei Insolvenz, in Abstimmung mit Insolvenzverwaltern und Vermietern.</p><span class="to">Betriebsauflösung {ARR}</span></a></li>
          <li><a href="schluessel-service.html"><h3>Sie können nicht vor Ort sein</h3><p>Nach Absprache, Beauftragung und Nachweis Ihrer Berechtigung übernehmen wir Besichtigung, Räumung und Übergabe.</p><span class="to">Schlüssel-Service {ARR}</span></a></li>
        </ul>
      </div>
    </section>

    <section class="sec" aria-labelledby="leistungen-title">
      <div class="wrap split wide-left">
        <div>
          <div class="svc-group"><h3>Für Privatpersonen, Angehörige und Erben</h3>{svc_list(privat)}</div>
          <div class="svc-group"><h3>Für Unternehmen, Handwerk und Gewerbe</h3>{svc_list(gew)}</div>
        </div>
        <div class="sticky">
          <p class="kicker">Leistungen</p>
          <h2 id="leistungen-title">Vom Keller bis zur Werkhalle.</h2>
          <p class="lead">Ein Ansprechpartner, der bewertet, räumt, verwertet und fachgerecht entsorgt – für eine Wohnung genauso wie für einen kompletten Betrieb.</p>
          <a class="textlink" href="leistungen.html">Alle Leistungen im Überblick {ARR}</a>
        </div>
      </div>
    </section>

    <section class="sec on-dark" aria-labelledby="wert-title">
      <div class="wrap wert">
        <div>
          <p class="kicker">Wertverrechnung</p>
          <h2 id="wert-title">Was noch Wert hat,<br><em>arbeitet für Sie.</em></h2>
          <p class="lead">Möbel, Antiquitäten, Sammlungen, Werkzeuge oder Maschinen: Vieles aus einem Haushalt oder Betrieb hat noch einen wirtschaftlichen Wert. Wir schätzen es bei der Besichtigung ein und können es im Angebot anrechnen.</p>
          <p>Wie viel angerechnet werden kann, hängt immer vom Einzelfall ab. Pauschale Zusagen machen wir bewusst nicht – dafür ein Angebot, das Sie nachvollziehen können.</p>
          <a class="textlink" href="wertverrechnung.html">So funktioniert die Wertverrechnung {ARR}</a>
        </div>
        {RECEIPT}
      </div>
    </section>

    <section class="sec proof" aria-labelledby="projekte-title">
      <div class="wrap proof-grid">
        {compare("hof-metall", "hof-tor", "Gewerbehof", HOF_CAP, "(max-width: 900px) 92vw, 58vw")}
        <div>
          <p class="kicker">Aus der Praxis</p>
          <h2 id="projekte-title">Derselbe Hof,<br><em>vorher und nachher.</em></h2>
          <p class="lead">Echte Aufnahmen aus unserem Arbeitsalltag – ziehen Sie den Regler und sehen Sie, wie aus einem Lagerplatz wieder freie Fläche wurde.</p>
          <ul class="refs-mini">
            <li><b>Schlossereibetrieb nahe Schwäbisch Gmünd</b><span>Ankauf mit Maschinen- und Fuhrpark, Übergabe an den Insolvenzverwalter</span></li>
            <li><b>Mehrmarken-Autohaus in Singen</b><span>Ankauf der gesamten Werkstattausstattung bei einer Firmeninsolvenz</span></li>
          </ul>
          <a class="btn btn-line" href="projekte.html">Alle Projekte ansehen {ARR}</a>
        </div>
      </div>
    </section>

    <section class="sec bg-papier" aria-labelledby="vertrauen-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="kicker">Unsere Arbeitsweise</p>
          <h2 id="vertrauen-title">Was Sie von uns erwarten dürfen.</h2>
          <p class="lead">Eine Haushaltsauflösung oder ein Nachlass ist oft mit Erinnerungen verbunden. Deshalb arbeiten wir ruhig, sorgfältig und so, wie wir es mit Ihnen besprochen haben.</p>
        </div>
        <ul class="values">
          <li><h3>Diskret</h3><p>Was wir in Ihren Räumen sehen, bleibt unter uns.</p></li>
          <li><h3>Respektvoll</h3><p>Wir gehen behutsam mit Dingen um, an denen Erinnerungen hängen.</p></li>
          <li><h3>Klar</h3><p>Besichtigung, Angebot, Räumung – Sie wissen vorher, was passiert.</p></li>
          <li><h3>Fair</h3><p>Sachliche Bewertung und eine nachvollziehbare Wertverrechnung.</p></li>
        </ul>
      </div>
    </section>

    <section class="sec kauf-home bereich-kaufhaus" aria-labelledby="kaufhaus-title">
      <div class="wrap kauf-grid">
        <div>
          <p class="kicker">Schnäppchenkaufhaus Bad&nbsp;Saulgau</p>
          <h2 id="kaufhaus-title">Was hier ankommt,<br><em>sucht ein neues Zuhause.</em></h2>
          <p class="lead">Aus Verwertungen wird eine zweite Chance: Maschinen, Werkzeuge und Materialien in Industrie- und Handwerksqualität, dazu Antiquitäten und hochwertiger Trödel – auf mehr als 1.250&nbsp;m² und mit ständig wechselndem Sortiment.</p>
          <ul class="fund-tags" aria-label="Was Sie bei uns finden können">
            <li>Maschinen</li><li>Werkzeug</li><li>Material</li><li>Antiquitäten</li><li>Trödel</li>
          </ul>
          <span class="badge">{icon("cal")}{BESUCH}</span>
          <div class="actions">
            <a class="btn" href="schnaeppchenkaufhaus.html">Zum Schnäppchenkaufhaus {ARR}</a>
            <a class="btn btn-line" href="{KA}" rel="noopener">Aktuelle Angebote {EXT}<span class="sr-only">(Kleinanzeigen, externe Website)</span></a>
          </div>
        </div>
        <div class="table-prints">
          <div class="print">{print_fig("werkstatt-hubwagen", None, "(max-width: 900px) 60vw, 34vw")}</div>
          <div class="print">{print_fig("sammlung", None, "(max-width: 900px) 50vw, 28vw")}</div>
        </div>
      </div>
    </section>
"""
    body += faq_block(faqs, "Kurz beantwortet", bg="bg-papier")
    body += invite()
    page("index.html", "Entrümpelung &amp; Haushaltsauflösung Bad Saulgau | ReEntOpti",
         "ReEntOpti aus Bad Saulgau: Entrümpelungen, Haushaltsauflösungen, Nachlass- und Betriebsauflösungen mit Wertverrechnung – regional und überregional. Dazu das Schnäppchenkaufhaus, Besuch nach Vereinbarung.",
         graph, body)


# ================================================================ LEISTUNGEN (Übersicht Bereich A)
def build_leistungen():
    trail = [("./", "Start"), ("leistungen.html", "Leistungen")]
    graph = [dict(BUSINESS), crumbs_ld(trail),
             {"@type": "ItemList", "name": "Leistungen von ReEntOpti", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "name": strip(s["title"]), "url": SITE + s["slug"] + ".html"}
                 for i, s in enumerate(SERVICES)]}]
    privat = [s for s in SERVICES if s["group"] == "privat"]
    gew = [s for s in SERVICES if s["group"] == "gewerbe"]
    body = page_head(trail, "Räumen &amp; Verwerten", "Unsere Leistungen im Überblick",
                     "Wir räumen, bewerten, verwerten und entsorgen – für Privatpersonen, Erben und Eigentümer ebenso wie für Unternehmen. Was noch Wert hat, kann im Angebot angerechnet werden.",
                     actions=a_actions())
    body += f"""
    <section class="sec" aria-labelledby="liste-title">
      <div class="wrap split wide-left">
        <div>
          <h2 class="sr-only" id="liste-title">Leistungen nach Zielgruppe</h2>
          <div class="svc-group"><h3>Für Privatpersonen, Angehörige und Erben</h3>{ledger(privat)}</div>
          <div class="svc-group"><h3>Für Unternehmen, Handwerk und Gewerbe</h3>{ledger(gew)}</div>
          <div class="svc-group"><h3>Unser Grundsatz bei jedem Auftrag</h3>{ledger([SVC["wertverrechnung"]], numbered=False)}</div>
        </div>
        <div class="sticky">
          <p class="kicker">Unser Grundsatz</p>
          <h2 style="font-size:clamp(1.5rem,2.2vw,1.9rem)">Erst verwerten, dann entsorgen.</h2>
          <p class="muted">Bei jedem Auftrag schauen wir zuerst, was noch Wert hat. Das schont die Umwelt – und kann Ihre Kosten senken.</p>
          <a class="textlink" href="wertverrechnung.html">Zur Wertverrechnung {ARR}</a>
        </div>
      </div>
    </section>

    <section class="sec bg-papier" id="sonderaufgaben" aria-labelledby="sonder-title">
      <div class="wrap split center">
        <div>
          <p class="kicker">Sonderaufgaben</p>
          <h2 id="sonder-title">Passt Ihr Anliegen in keine Schublade?</h2>
        </div>
        <div>
          <p class="lead">Nicht jede Aufgabe lässt sich einer Kategorie zuordnen. Schildern Sie uns Ihr Vorhaben – wir sagen Ihnen ehrlich, ob und wie wir helfen können.</p>
          <div class="actions"><a class="btn" href="tel:{TEL}">{icon("phone")}Anliegen besprechen</a><a class="btn btn-line" href="mailto:{MAIL}">{icon("mail")}Anfrage per E-Mail senden</a></div>
        </div>
      </div>
    </section>
"""
    body += f"""
    <section class="sec-tight bg-karton bereich-kaufhaus" aria-labelledby="kauf-hint">
      <div class="wrap split center">
        <h2 id="kauf-hint" style="margin:0">Sie möchten nicht räumen lassen, sondern einkaufen?</h2>
        <div><p class="lead">Dann sind Sie in unserem Schnäppchenkaufhaus richtig – {BESUCH}.</p><a class="btn" href="schnaeppchenkaufhaus.html">Zum Schnäppchenkaufhaus {ARR}</a></div>
      </div>
    </section>
"""
    body += cta_a()
    page("leistungen.html", "Leistungen: Entrümpelung, Auflösung &amp; Verwertung | ReEntOpti",
         "Entrümpelungen, Haushaltsauflösungen, Nachlassverwertung, Betriebsauflösungen, Antiquitäten-Ankauf, Schlüssel-Service und Wertverrechnung – von ReEntOpti aus Bad Saulgau, regional und überregional.",
         graph, body)


# ================================================================ LEISTUNGSSEITEN (Bereich A)
def service_page(slug, title_tag, desc, h1, lead, body, faqs, image, caption, kicker="Räumen &amp; Verwerten",
                 proc=STD_STEPS, proc_title="So läuft es ab", reach=True, extra_head="", visual=None):
    s = SVC[slug]
    trail = [("./", "Start"), ("leistungen.html", "Leistungen"), (slug + ".html", s["nav"])]
    graph = [{"@type": "Service", "@id": SITE + slug + ".html#service", "name": strip(s["title"]), "description": strip(desc),
              "serviceType": strip(s["title"]), "provider": {"@id": SITE + "#business"}, "url": SITE + slug + ".html"},
             dict(BUSINESS), crumbs_ld(trail)]
    if faqs:
        graph.append(faq_ld(faqs))
    if visual is None and image is not None:
        image = TILE_IMG[slug]          # Leitbild der Leistung (einheitlich mit dem Register)
    html = page_head(trail, kicker, h1, lead, image=image, caption=caption, actions=a_actions(), extra=extra_head, visual=visual)
    html += body
    if proc:
        html += f"""
    <section class="sec bg-papier" aria-labelledby="ablauf-title">
      <div class="wrap">
        <div class="sec-head"><p class="kicker">Ablauf</p><h2 id="ablauf-title">{proc_title}</h2></div>
        {steps(proc)}
      </div>
    </section>
"""
    if faqs:
        html += faq_block(faqs, f"Fragen zu: {s['nav']}", bg="")
    html += related(slug)
    html += cta_a()
    page(slug + ".html", title_tag, desc, graph, html)


def build_services():
    # ---------- Entrümpelung
    body = f"""
    <section class="sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="kicker">Leistungsumfang</p>
          <h2 id="umfang-title">Wieder Luft zum Atmen.</h2>
          <p class="lead">Ob vollgestellter Keller, Dachboden, Garage, Wohnung, Haus oder Grundstück: Wir räumen gründlich und trennen dabei, was verwertet und was entsorgt wird.</p>
        </div>
        <ul class="checks">
          <li>Entrümpelung von Wohnungen, Häusern, Kellern, Dachböden, Garagen und Grundstücken</li>
          <li>Auch schwierige Fälle – etwa stark vermüllte Wohnungen oder Wohnungen nach Mietnomaden</li>
          <li>Kostenlose Beratung, Besichtigung und ein unverbindliches Angebot</li>
          <li>Räumung unter Beachtung der gesetzlichen Bestimmungen</li>
          <li>Sach- und fachgerechte Entsorgung</li>
          <li>Verwertbare Gegenstände können angerechnet werden – <a href="wertverrechnung.html">zur Wertverrechnung</a></li>
        </ul>
      </div>
    </section>

    <section class="sec-tight" aria-labelledby="praxis-title" style="padding-top:0">
      <div class="wrap split center">
        <div>
          <p class="kicker">Aus der Praxis</p>
          <h2 id="praxis-title">Eine Wohnung unter erschwerten Bedingungen</h2>
          <p>Eine Wohnungsentrümpelung unter schwierigen Voraussetzungen – im Anschluss konnte die Immobilie über die Sparkasse zu einem guten Preis verkauft werden.</p>
        </div>
        <div class="print">{print_fig("inspektion", None, "(max-width: 900px) 92vw, 40vw")}</div>
      </div>
    </section>
"""
    faqs = [Q_BESICHT,
            ("Übernehmen Sie auch stark vermüllte Wohnungen?",
             "Ja. Wir übernehmen auch schwierige Fälle, etwa stark vermüllte Wohnungen oder Wohnungen nach Mietnomaden – mit der nötigen Sorgfalt und fachgerechter Entsorgung."),
            Q_WERT, Q_EINSATZ]
    service_page("entruempelungen", "Entrümpelung Bad Saulgau – Wohnung, Haus, Keller | ReEntOpti",
                 "Entrümpelung von Wohnungen, Häusern, Kellern und Grundstücken – auch schwierige Fälle. Kostenlose Besichtigung, fachgerechte Entsorgung, Wertverrechnung. ReEntOpti, Bad Saulgau.",
                 "Entrümpelung in Bad Saulgau und darüber hinaus",
                 "Wir räumen Wohnungen, Häuser, Keller, Dachböden und Grundstücke – gründlich, fachgerecht und mit Blick für das, was noch Wert hat.",
                 body, faqs, "inspektion", "Sichtung mit Schutzausrüstung")

    # ---------- Haushaltsauflösung
    body = f"""
    <section class="sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="kicker">Leistungsumfang</p>
          <h2 id="umfang-title">Erst bewerten, dann räumen.</h2>
          <p class="lead">Jede Haushaltsauflösung beginnt bei uns mit einer Besichtigung. Dabei schauen wir genau hin – denn was noch Wert hat, kann Ihre Kosten senken.</p>
          <ul class="checks">
            <li>Kostenlose Besichtigung des Haushalts</li>
            <li>Einschätzung von Mobiliar, Wertgegenständen, Sammlungen und Hausrat</li>
            <li>Haushaltsauflösung mit Wertverrechnung</li>
            <li>Auf Wunsch persönliche Gegenstände und Unterlagen sichern, bevor geräumt wird</li>
            <li>Auf Wunsch ohne Ihre Anwesenheit – mit dem <a href="schluessel-service.html">Schlüssel-Service</a></li>
          </ul>
        </div>
        <div class="notice">
          <h3>Bevor geräumt wird</h3>
          <p>Sie sagen uns, was bleiben soll: Erinnerungsstücke, Fotos, Unterlagen. Erst wenn alles abgesprochen ist, beginnen wir – und was noch Wert hat, wird bei der Besichtigung eingeschätzt.</p>
          <ul class="tags" aria-label="Beispiele für Dinge, die wir einschätzen"><li>Mobiliar</li><li>Wertgegenstände</li><li>Sammlungen</li><li>Hausrat</li></ul>
        </div>
      </div>
    </section>
"""
    faqs = [("Was passiert bei der Besichtigung?",
             "Wir sehen uns den Haushalt an, besprechen Ihre Wünsche und schätzen ein, welche Gegenstände verwertbar sind. Darauf baut unser Angebot auf."),
            ("Kann ich Erinnerungsstücke vorher heraussuchen?",
             "Selbstverständlich. Sagen Sie uns, was Sie behalten möchten – wir räumen erst, wenn alles abgesprochen ist."),
            Q_WERT,
            ("Muss ich bei der Haushaltsauflösung dabei sein?",
             "Nicht zwingend. Mit unserem Schlüssel-Service ist eine Auflösung nach individueller Absprache, Beauftragung und Prüfung Ihrer Berechtigung auch ohne Ihre Anwesenheit möglich."),
            Q_EINSATZ]
    service_page("haushaltsaufloesungen", "Haushaltsauflösung Bad Saulgau mit Wertverrechnung | ReEntOpti",
                 "Haushaltsauflösung mit kostenloser Besichtigung, sachlicher Bewertung und Wertverrechnung. Auf Wunsch mit Schlüssel-Service. ReEntOpti aus Bad Saulgau – regional und überregional.",
                 "Haushaltsauflösung mit Wertverrechnung",
                 "Vom Keller bis zum Dachboden: Wir lösen Haushalte vollständig auf, bewerten fair und rechnen verwertbare Gegenstände an. Auf Wunsch, ohne dass Sie vor Ort sein müssen.",
                 body, faqs, "bibliothek", "Wohnraum vor der Auflösung")

    # ---------- Nachlassverwertung
    body = f"""
    <section class="sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="kicker">Mit Pietät und Sorgfalt</p>
          <h2 id="umfang-title">Erinnerungen mit Respekt behandeln.</h2>
          <p class="lead">Ein Nachlass ist mehr als ein Inventar. Wir nehmen uns Zeit, gehen behutsam vor und besprechen jeden Schritt mit Ihnen.</p>
          <ul class="checks">
            <li>Persönliche Beratung von Erben und Angehörigen</li>
            <li>Sachliche Bewertung von Möbeln, Antiquitäten und Sammlungen</li>
            <li>Ankauf von Antiquitäten und Sammlungen</li>
            <li>Nachlassverwertung mit Wertverrechnung</li>
            <li>Auf Wunsch ohne Ihre Anwesenheit – mit dem <a href="schluessel-service.html">Schlüssel-Service</a></li>
          </ul>
        </div>
        <div class="notice">
          <h3>Was wir bei einem Nachlass bewerten</h3>
          <p>Möbel, Antiquitäten und Sammlungen schätzen wir sachlich ein. Was wir ankaufen, wird bezahlt oder angerechnet – was bleiben soll, bleibt.</p>
          <ul class="tags" aria-label="Beispiele für Gegenstände, die wir bewerten">
            <li>Münzen</li><li>Orden</li><li>Uniformen</li><li>Blechspielzeug</li><li>Puppen</li><li>Möbel</li><li>Sakrale Gegenstände</li>
          </ul>
        </div>
      </div>
    </section>
"""
    faqs = [("Wie gehen Sie mit persönlichen Dingen um?",
             "Diskret und respektvoll. Wir besprechen vorab, was Sie behalten möchten und wie mit persönlichen Unterlagen umgegangen werden soll."),
            ("Kaufen Sie Gegenstände aus dem Nachlass an?",
             "Ja. Wir kaufen Antiquitäten und Sammlungen an – zum Beispiel Münzen, Orden, Uniformen, Blechspielzeug, Puppen, Möbel und sakrale Gegenstände. Andere verwertbare Gegenstände können im Angebot angerechnet werden."),
            ("Ich wohne nicht in der Nähe – geht das trotzdem?",
             "Ja. Mit unserem Schlüssel-Service ist eine Nachlassverwertung nach individueller Absprache, Beauftragung und Prüfung Ihrer Berechtigung auch ohne Ihre Anwesenheit möglich. " + EINSATZ),
            Q_WERT]
    service_page("nachlassverwertungen", "Nachlassverwertung &amp; Nachlassauflösung | ReEntOpti Bad Saulgau",
                 "Nachlassverwertung für Erben und Angehörige: diskret, mit Pietät, sachlicher Bewertung, Ankauf von Antiquitäten und Wertverrechnung. ReEntOpti aus Bad Saulgau.",
                 "Nachlassverwertung für Erben und Angehörige",
                 "Wenn ein Haushalt nach einem Todesfall aufgelöst werden muss, braucht es Ruhe, Diskretion und einen verlässlichen Partner. Wir bewerten sachlich, kaufen an, was sich verwerten lässt, und kümmern uns um den Rest.",
                 body, faqs, "retro-raum", "Geräumter Wohnraum")

    # ---------- Betriebsauflösung
    body = f"""
    <section class="sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="kicker">Handel · Handwerk · Industrie</p>
          <h2 id="umfang-title">Vom Warenlager bis zur Produktionsstätte.</h2>
          <ul class="checks">
            <li>Bewertung von Anlagen, Fahrzeugen, Maschinen und Warenlager</li>
            <li>Verwertung oder Ankauf von betrieblichem Umlaufvermögen</li>
            <li>Räumung kompletter Unternehmen und Produktionsstätten</li>
            <li>Auch bei Firmeninsolvenzen – in Abstimmung mit Insolvenzverwaltern und Vermietern</li>
            <li>Übergabe der geräumten Immobilie</li>
          </ul>
        </div>
        <div class="print">{print_fig("autohaus-pylon", None, "(max-width: 900px) 92vw, 40vw")}</div>
      </div>
    </section>

    <section class="sec-tight" aria-labelledby="ref-title" style="padding-top:0">
      <div class="wrap">
        <div class="sec-head"><p class="kicker">Referenzen</p><h2 id="ref-title">Zwei Beispiele aus Firmeninsolvenzen</h2></div>
        <ul class="refs">
          <li><p class="r-cat">Betriebsauflösung · Insolvenz</p><h3>Schlossereibetrieb nahe Schwäbisch Gmünd</h3><p>Ankauf des Betriebs mit gesamtem Maschinen- und Fuhrpark.</p><p>Übergabe der Immobilie an den Insolvenzverwalter.</p></li>
          <li><p class="r-cat">Betriebsauflösung · Insolvenz</p><h3>Mehrmarken-Autohaus in Singen</h3><p>Ankauf der gesamten Werkstattausstattung.</p><p>Übergabe der Immobilie an den Vermieter.</p></li>
        </ul>
      </div>
    </section>
"""
    proc = [("Vertrauliches Erstgespräch", "Sie schildern uns Betrieb, Umfang und Zeitrahmen."),
            ("Bewertung vor Ort", "Wir bewerten Anlagen, Fahrzeuge, Maschinen und Warenlager."),
            ("Ankauf &amp; Verwertung", "Wir kaufen an oder verwerten das betriebliche Umlaufvermögen."),
            ("Räumung &amp; Übergabe", "Wir räumen und übergeben die Immobilie – etwa an Vermieter oder Insolvenzverwalter.")]
    faqs = [("Übernehmen Sie Betriebsauflösungen bei Insolvenz?",
             "Ja. Wir arbeiten auch bei Firmeninsolvenzen – in Abstimmung mit Insolvenzverwaltern und Vermietern – und übergeben die Immobilie anschließend geräumt."),
            ("Was bewerten Sie?", "Anlagen, Fahrzeuge, Maschinen und Warenlager. Betriebliches Umlaufvermögen verwerten wir oder kaufen es an."),
            ("Für welche Branchen?", "Für Betriebe aus Handel, Handwerk und Industrie – bis hin zur Räumung kompletter Unternehmen und Produktionsstätten."),
            Q_EINSATZ]
    service_page("betriebsaufloesungen", "Betriebsauflösung &amp; Firmenauflösung | ReEntOpti Bad Saulgau",
                 "Betriebsauflösungen für Handel, Handwerk und Industrie: Bewertung und Ankauf von Maschinen, Anlagen und Warenlager, Räumung – auch bei Insolvenz. Regional und überregional.",
                 "Betriebsauflösung für Handel, Handwerk und Industrie",
                 "Wir bewerten, kaufen an, verwerten und räumen – vom Warenlager bis zur kompletten Produktionsstätte. Auch bei Firmeninsolvenzen, in Abstimmung mit Insolvenzverwaltern und Vermietern.",
                 body, faqs, "autowerkstatt", "Werkstattausstattung", kicker="Für Unternehmen", proc=proc)

    # ---------- Antiquitäten-Ankauf (Sie verkaufen an uns)
    body = f"""
    <section class="sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="kicker">Was wir ankaufen</p>
          <h2 id="umfang-title">Wertvolles erkennen. Fair bezahlen.</h2>
          <p class="lead">Der Verkauf von Wertgegenständen ist Vertrauenssache. Wir bewerten sachlich und nachvollziehbar – bieten Sie uns gerne an, was Sie verkaufen möchten.</p>
          <ul class="tags" aria-label="Beispiele für Ankaufsgegenstände">
            <li>Altgold &amp; Zahngold</li><li>Gold- &amp; Silbermünzen</li><li>Blechspielzeug</li><li>Puppen</li><li>Möbel</li>
            <li>Bilder &amp; Ölgemälde</li><li>Porzellan</li><li>Orden &amp; Uniformen</li><li>Postkarten</li><li>Sakrale Gegenstände</li><li>Komplette Sammlungen</li>
          </ul>
        </div>
        <ul class="values one-col">
          <li><h3>Sachliche Bewertung</h3><p>Ehrlich und nachvollziehbar – damit beide Seiten zufrieden sind.</p></li>
          <li><h3>Barzahlung</h3><p>Bei Einigung zahlen wir den vereinbarten Ankaufspreis in bar.</p></li>
          <li><h3>Bei uns oder bei Ihnen</h3><p>Sie kommen nach Terminvereinbarung zu uns nach Bad Saulgau – oder wir kommen auf Wunsch zu Ihnen.</p></li>
        </ul>
      </div>
    </section>

    <section class="sec-tight bg-karton bereich-kaufhaus" aria-labelledby="kauf-hint">
      <div class="wrap split center">
        <div><p class="kicker">Gut zu wissen</p><h2 id="kauf-hint" style="margin:0">Sie möchten Antiquitäten <em>kaufen</em>, nicht verkaufen?</h2></div>
        <div><p class="lead">Antiquitäten und Sammlerstücke aus unseren Verwertungen finden Sie in unserem Schnäppchenkaufhaus – {BESUCH}.</p><a class="btn" href="schnaeppchenkaufhaus.html">Zum Schnäppchenkaufhaus {ARR}</a></div>
      </div>
    </section>
"""
    proc = [("Termin vereinbaren", "Telefonisch oder per E-Mail – kostenlos und unverbindlich."),
            ("Bei uns oder bei Ihnen", "Sie besuchen uns in Bad Saulgau, oder wir kommen auf Wunsch zu Ihnen."),
            ("Sachliche Bewertung", "Wir sehen uns die Stücke an und nennen Ihnen einen Ankaufspreis."),
            ("Barzahlung", "Sind wir uns einig, zahlen wir in bar.")]
    faqs = [("Was kaufen Sie an?",
             "Zum Beispiel Altgold und Zahngold, Gold- und Silbermünzen, Blechspielzeug, Puppen, Möbel, Bilder und Ölgemälde, Porzellan, Orden, Uniformen, Postkarten, sakrale Gegenstände und komplette Sammlungen."),
            ("Wie wird bezahlt?", "In bar – nach einer sachlichen Bewertung und wenn wir uns über den Preis einig sind."),
            ("Kommen Sie auch zu mir nach Hause?", "Ja, auf Wunsch. Alternativ besuchen Sie uns nach Terminvereinbarung in der Moosheimer Straße 11 in Bad Saulgau."),
            ("Verkaufen Sie auch Antiquitäten?", "Ja – in unserem Schnäppchenkaufhaus. Der Besuch ist derzeit nur nach Vereinbarung möglich.")]
    service_page("antiquitaeten-ankauf", "Antiquitäten-Ankauf Bad Saulgau – Sammlungen, Münzen, Möbel | ReEntOpti",
                 "Sie möchten Antiquitäten, Münzen, Altgold oder Sammlungen verkaufen? ReEntOpti bewertet sachlich und kauft gegen Barzahlung an – in Bad Saulgau oder bei Ihnen vor Ort.",
                 "Antiquitäten-Ankauf: Sie verkaufen, wir bewerten fair",
                 "Möbel, Münzen, Porzellan oder eine ganze Sammlung: Wir sehen uns Ihre Stücke an, bewerten sie sachlich und kaufen gegen Barzahlung an – bei uns oder auf Wunsch bei Ihnen zu Hause.",
                 body, faqs, "sammlung", "Sammlerstücke", kicker="Ankauf", proc=proc, proc_title="So läuft der Ankauf ab")

    # ---------- Verwertung & Entsorgung
    body = f"""
    <section class="sec" aria-labelledby="umfang-title">
      <div class="wrap split center">
        <div>
          <p class="kicker">Kreislauf statt Container</p>
          <h2 id="umfang-title">Erst verwerten. Dann entsorgen.</h2>
          <p class="lead">Was noch gut ist, bekommt eine zweite Chance – über den Ankauf, in unserem Schnäppchenkaufhaus oder online. Erst der Rest wird entsorgt.</p>
          <ul class="checks">
            <li>Verwertung und Entsorgung aller Art</li>
            <li>Sach- und fachgerecht, unter Beachtung der gesetzlichen Bestimmungen</li>
            <li>Verwertbares wird verwertet und kann mit Ihrem Auftrag verrechnet werden</li>
          </ul>
        </div>
        {compare("hof-metall", "hof-tor", "Gewerbehof", HOF_CAP, "(max-width: 900px) 92vw, 40vw")}
      </div>
    </section>
"""
    faqs = [("Was entsorgen Sie?", "Verwertung und Entsorgung aller Art – sach- und fachgerecht und unter Beachtung der gesetzlichen Bestimmungen."),
            ("Wird alles entsorgt?", "Nein. Was noch Wert hat, wird verwertet – etwa durch Ankauf oder Verkauf – und kann mit Ihrem Auftrag verrechnet werden."),
            Q_EINSATZ]
    service_page("recycling-entsorgung", "Verwertung &amp; Entsorgung | ReEntOpti Bad Saulgau",
                 "Erst verwerten, dann entsorgen: ReEntOpti übernimmt Verwertung und fachgerechte Entsorgung aller Art und rechnet Verwertbares an. Standort Bad Saulgau.",
                 "Verwertung &amp; fachgerechte Entsorgung",
                 "Verwertung und Entsorgung aller Art – sach- und fachgerecht. Weil wir zuerst verwerten, landet bei uns deutlich weniger im Container.",
                 body, faqs, "hof-metall", "Metallprofile zur Verwertung", kicker="Für Unternehmen und Privat")

    # ---------- Wertverrechnung
    body = f"""
    <section class="sec" aria-labelledby="warum-title">
      <div class="wrap split">
        <div class="prose">
          <p class="kicker">Warum Gegenstände Wert haben</p>
          <h2 id="warum-title">Nicht alles, was raus muss, ist wertlos.</h2>
          <p class="lead">In vielen Haushalten und Betrieben stecken Dinge, für die es noch Käufer gibt: gut erhaltene Möbel, Antiquitäten, Sammlungen, Werkzeuge, Maschinen oder Materialien.</p>
          <p>Wir kennen die Wege, auf denen solche Gegenstände weiterverkauft werden – über unseren Ankauf, unser Schnäppchenkaufhaus und unser Profil auf Kleinanzeigen. Deshalb können wir verwertbare Gegenstände in unserem Angebot berücksichtigen.</p>
          <h3>Was das für Sie bedeutet</h3>
          <ul class="checks">
            <li>Verwertbare Gegenstände werden bei der Besichtigung eingeschätzt.</li>
            <li>Ihr Wert kann im Angebot angerechnet werden und so die Kosten der Räumung oder Auflösung reduzieren.</li>
            <li>Die Bewertung erfolgt immer individuell – je nach Zustand, Nachfrage und Menge.</li>
            <li>Für eine verlässliche Einschätzung ist in der Regel eine persönliche Besichtigung nötig.</li>
          </ul>
          <h3>Was wir nicht versprechen</h3>
          <p>Eine pauschal kostenlose Entrümpelung oder eine garantierte Auszahlung sagen wir nicht zu. Ob und in welcher Höhe eine Anrechnung möglich ist, erfahren Sie nach der Besichtigung – nachvollziehbar und ohne Verpflichtung.</p>
        </div>
        <div class="sticky">
          <ul class="values one-col">
            <li><h3>Sachlich</h3><p>Zustand, Nachfrage und Menge entscheiden – nicht ein Pauschalbetrag.</p></li>
            <li><h3>Nachvollziehbar</h3><p>Im Angebot sehen Sie, was angerechnet wird und wofür.</p></li>
            <li><h3>Ohne Verpflichtung</h3><p>Sie prüfen das Angebot in Ruhe. Erst danach wird beauftragt.</p></li>
          </ul>
        </div>
      </div>
    </section>
"""
    proc = [("Besichtigung", "Wir sehen uns das Objekt an und schätzen den Aufwand ein."),
            ("Bewertung", "Verwertbare Gegenstände werden individuell eingeschätzt."),
            ("Angebot mit Anrechnung", "Der Wert verwertbarer Gegenstände wird – wo möglich – angerechnet."),
            ("Sie entscheiden", "Sie prüfen das Angebot in Ruhe. Erst danach wird beauftragt.")]
    faqs = [Q_WERT,
            ("Ist die Räumung dann kostenlos?", "Das kann man nicht pauschal sagen. In manchen Fällen reduziert die Anrechnung die Kosten deutlich, in anderen kaum. Eine kostenlose Räumung sagen wir nicht pauschal zu."),
            ("Warum ist eine Besichtigung nötig?", "Zustand, Menge und Nachfrage lassen sich am Telefon oder auf Fotos meist nicht verlässlich einschätzen. Für ein faires Angebot sehen wir uns die Gegenstände deshalb in der Regel vor Ort an."),
            ("Kann ich einzelne Stücke behalten oder selbst verkaufen?", "Selbstverständlich. Sie entscheiden, was bleibt. Wir berücksichtigen das im Angebot.")]
    service_page("wertverrechnung", "Wertverrechnung bei Entrümpelung &amp; Haushaltsauflösung | ReEntOpti",
                 "Wie die Wertverrechnung bei ReEntOpti funktioniert: Verwertbare Gegenstände werden individuell bewertet und können die Kosten einer Entrümpelung oder Haushaltsauflösung senken.",
                 "Wertverrechnung: Was Wert hat, senkt Ihre Kosten",
                 "Bei Entrümpelungen, Haushalts-, Nachlass- und Betriebsauflösungen berücksichtigen wir, was sich noch verwerten lässt. Sachlich bewertet, individuell und ohne leere Versprechen.",
                 body, faqs, None, None, kicker="Unser Grundsatz", proc=proc, proc_title="Von der Besichtigung zum Angebot", visual=RECEIPT)

    # ---------- Schlüssel-Service
    body = f"""
    <section class="sec" aria-labelledby="fuer-title">
      <div class="wrap split">
        <div>
          <p class="kicker">Für wen der Schlüssel-Service gedacht ist</p>
          <h2 id="fuer-title">Wenn Sie nicht selbst vor Ort sein können.</h2>
          <ul class="checks">
            <li><b>Angehörige</b>, die eine Wohnung auflösen müssen, aber weit entfernt leben</li>
            <li><b>Erben</b>, die sich um einen Nachlass kümmern und nicht jedes Mal anreisen können</li>
            <li><b>Eigentümer</b>, die eine Immobilie aus der Ferne räumen lassen möchten</li>
            <li><b>Alle mit wenig Zeit</b> – oder wenn der Abschied vor Ort zu schwer fällt</li>
          </ul>
        </div>
        <div class="notice notice-light">
          <h3>Wichtig: nur mit Auftrag und Berechtigung</h3>
          <p>Eine Schlüsselübergabe und Räumung erfolgen ausschließlich nach individueller Absprache, entsprechender Beauftragung und Nachweis Ihrer Berechtigung für das Objekt – zum Beispiel als Eigentümer, Erbe oder Bevollmächtigter. Die Einzelheiten klären wir im persönlichen Gespräch.</p>
        </div>
      </div>
    </section>
"""
    proc = [("Persönliche Absprache", "Wir klären Umfang, Wünsche und Ihre Berechtigung für das Objekt – telefonisch oder per E-Mail."),
            ("Schlüsselübergabe", "Wie und wo der Schlüssel übergeben wird, vereinbaren wir individuell."),
            ("Besichtigung &amp; Angebot", "Wir besichtigen das Objekt und erstellen Ihnen ein Angebot."),
            ("Räumung &amp; Abnahme", "Wir räumen nach Ihren Vorgaben. Zum Schluss nehmen Sie das Objekt ab.")]
    faqs = [("Wie übergebe ich den Schlüssel?", "Das vereinbaren wir individuell mit Ihnen, sobald der Auftrag besprochen ist."),
            ("Welche Nachweise brauchen Sie?", "Wir benötigen einen Nachweis, dass Sie über das Objekt verfügen dürfen – etwa als Eigentümer, Erbe oder Bevollmächtigter. Welche Unterlagen im Einzelfall passen, besprechen wir mit Ihnen."),
            ("Erfahre ich, wie die Räumung läuft?", "Ja. Wir stimmen mit Ihnen ab, wie und wann Sie informiert werden möchten."),
            Q_EINSATZ]
    service_page("schluessel-service", "Schlüssel-Service: Räumung ohne Anwesenheit | ReEntOpti Bad Saulgau",
                 "Haushaltsauflösung oder Nachlassverwertung, ohne selbst vor Ort zu sein: Der Schlüssel-Service von ReEntOpti für Angehörige, Erben und Eigentümer – nach Absprache und Legitimation.",
                 "Schlüssel-Service: Räumung, ohne dass Sie vor Ort sein müssen",
                 "Für Angehörige, Erben und Eigentümer, die nicht selbst anreisen können: Nach Absprache übernehmen wir Besichtigung, Räumung und Übergabe – Sie behalten den Überblick.",
                 body, faqs, "raum-leer", "Leer geräumtes Zimmer", kicker="Räumen &amp; Verwerten", proc=proc, proc_title="So funktioniert der Schlüssel-Service")


# ================================================================ SCHNÄPPCHENKAUFHAUS (Bereich B)
def build_kaufhaus():
    slug = "schnaeppchenkaufhaus"
    trail = [("./", "Start"), (slug + ".html", "Schnäppchenkaufhaus")]
    faqs = [("Wann hat das Schnäppchenkaufhaus geöffnet?",
             f"Der Besuch ist derzeit ausschließlich nach Vereinbarung möglich. Rufen Sie uns an oder schreiben Sie an {MAIL} – wir stimmen einen Termin mit Ihnen ab."),
            ("Was gibt es im Schnäppchenkaufhaus?",
             "Ein wechselndes Sortiment aus Verwertungen: Maschinen, Materialien, Werkzeuge und Gerätschaften in Industrie- und Handwerksqualität sowie Antiquitäten und hochwertiger Trödel aus Nachlässen und Haushaltsauflösungen."),
            ("Kann ich vorab fragen, ob etwas vorrätig ist?",
             "Ja, gerne. Fragen Sie telefonisch oder per E-Mail nach dem aktuellen Bestand."),
            ("Wo finde ich aktuelle Angebote online?",
             "Einen Teil unseres Sortiments bieten wir auf unserem Kleinanzeigen-Profil an. Das Angebot wechselt laufend."),
            ("Wo ist das Schnäppchenkaufhaus?", f"ReEntOpti, {STREET}, {ZIP} {CITY}.")]
    graph = [dict(BUSINESS), crumbs_ld(trail), faq_ld(faqs)]
    actions = (f'<a class="btn" href="tel:{TEL}">{icon("phone")}Besuch vereinbaren</a>'
               f'<a class="btn btn-line" href="{KA}" rel="noopener">Aktuelle Angebote entdecken {EXT}<span class="sr-only">(Kleinanzeigen, externe Website)</span></a>')
    body = page_head(trail, "Stöbern &amp; Kaufen", "Schnäppchen&shy;kaufhaus Bad Saulgau",
                     "Maschinen, Werkzeuge und Materialien in Industrie- und Handwerksqualität, dazu Antiquitäten und hochwertiger Trödel: Auf mehr als 1.250 m² Verkaufsfläche wechselt unser Sortiment ständig – zu moderaten Preisen.",
                     image="werkstatt-hubwagen", caption="Maschinen, Geräte und ein antiker Schrank",
                     actions=actions, extra=f'<span class="badge">{icon("cal")}{BESUCH}</span>')
    body += f"""
    <section class="sec" aria-labelledby="sortiment-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="kicker">Sortiment</p>
          <h2 id="sortiment-title">Jeder Besuch ist anders.</h2>
          <p class="lead">Unsere Ware stammt aus Haushalts-, Nachlass- und Betriebsauflösungen. Deshalb gibt es kein festes Programm – sondern immer wieder neue Fundstücke.</p>
        </div>
        <ul class="inventory">
          <li><h3>Maschinen &amp; Anlagen</h3><p>Aus Industrie, Handwerk und Werkstätten.</p></li>
          <li><h3>Werkzeuge &amp; Gerätschaften</h3><p>In Industrie- und Handwerksqualität.</p></li>
          <li><h3>Materialien &amp; Ersatzteile</h3><p>Betriebsausstattung und Material aus Verwertungen.</p></li>
          <li><h3>Antiquitäten &amp; Sammlerstücke</h3><p>Möbel, Porzellan, Spielzeug und mehr aus Nachlässen.</p></li>
          <li><h3>Hochwertiger Trödel</h3><p>Besonderes und Alltägliches aus Haushaltsauflösungen.</p></li>
        </ul>
      </div>
    </section>

    <section class="sec bg-karton" aria-labelledby="besuch-title">
      <div class="wrap split">
        <div>
          <span class="badge">{icon("cal")}{BESUCH}</span>
          <h2 id="besuch-title" style="margin-top:1.5rem">So vereinbaren Sie Ihren Besuch</h2>
          <p class="lead">Das Schnäppchenkaufhaus ist derzeit ausschließlich nach Vereinbarung geöffnet. So nehmen wir uns Zeit für Sie – und können vorab sagen, ob das Gesuchte da ist.</p>
          <p>ReEntOpti · {STREET} · {ZIP} {CITY}<br><a class="textlink" href="{MAPS}" rel="noopener">Route planen (Google Maps) {EXT}<span class="sr-only">, externe Website</span></a></p>
        </div>
        <div>
          {steps([("Anrufen oder schreiben", f'<a href="tel:{TEL}">Rufen Sie uns an</a> oder schreiben Sie an <a href="mailto:{MAIL}">{MAIL}</a>.'),
                  ("Termin abstimmen", "Wir finden gemeinsam einen passenden Zeitpunkt."),
                  ("Vor Ort stöbern", "Sie sehen sich in Ruhe um – und fragen gerne nach.")])}
        </div>
      </div>
    </section>

    <section class="sec" aria-labelledby="online-title">
      <div class="wrap split center">
        <div>
          <p class="kicker">Online stöbern</p>
          <h2 id="online-title">Aktuelle Angebote auf Kleinanzeigen</h2>
          <p class="lead">Nicht jeder Käufer wohnt um die Ecke. Einen Teil unseres Sortiments bieten wir deshalb auch online an – vor allem Maschinen, Ersatzteile, Werkzeuge und Betriebsausstattung.</p>
          <a class="btn" href="{KA}" rel="noopener">Zum Kleinanzeigen-Profil {EXT}<span class="sr-only">(externe Website)</span></a>
        </div>
        <div class="contact-card">
          <h3>Unser Profil auf Kleinanzeigen</h3>
          <ul class="contact-lines">
            <li><span class="lbl">Anbieter</span><span class="val sm">Gewerblicher Anbieter</span></li>
            <li><span class="lbl">Aktiv seit</span><span class="val sm">03.01.2015</span><span class="note">Datum des Plattform-Profils – nicht das Gründungsjahr des Unternehmens.</span></li>
          </ul>
        </div>
      </div>
    </section>

    <section class="sec-tight bg-papier" aria-labelledby="ankauf-hint">
      <div class="wrap split center">
        <h2 id="ankauf-hint" style="margin:0">Sie möchten Antiquitäten verkaufen statt kaufen?</h2>
        <div><p class="lead">Dann ist unser Antiquitäten-Ankauf der richtige Ansprechpartner.</p><a class="textlink" href="antiquitaeten-ankauf.html">Zum Antiquitäten-Ankauf {ARR}</a></div>
      </div>
    </section>
"""
    body += faq_block(faqs, "Fragen zum Kaufhaus", sub="Sie suchen etwas Bestimmtes? Fragen Sie einfach nach.", bg="", kauf=True)
    body += cta_b()
    page(slug + ".html", "Schnäppchenkaufhaus Bad Saulgau – Besuch nach Vereinbarung | ReEntOpti",
         "Schnäppchenkaufhaus in Bad Saulgau: Maschinen, Werkzeuge, Materialien, Antiquitäten und Trödel aus Verwertungen auf über 1.250 m². Besuch nach Vereinbarung, Angebote auch auf Kleinanzeigen.",
         graph, body, kauf=True)


# ================================================================ PROJEKTE
GALLERY = [
    ("Wohnräume", [("bibliothek", "Wohnzimmer vor der Auflösung"), ("raum-leer", "Leer geräumtes Zimmer"),
                   ("retro-raum", "Geräumter Wohnraum"), ("inspektion", "Sichtung mit Schutzausrüstung"),
                   ("abstellkammer", "Abstellraum vor der Räumung")]),
    ("Gewerbe &amp; Industrie", [("autowerkstatt", "Werkstattausstattung"), ("halle-leer", "Geräumte Halle"),
                                 ("werkstatt-hubwagen", "Maschinen &amp; Gerätschaften"), ("autohaus-pylon", "Einsatz auf einem Gewerbehof"),
                                 ("gewerbe-fassade", "Gewerbeobjekt")]),
    ("Keller &amp; Außenbereiche", [("garten-winter", "Verwildertes Grundstück"), ("garten-herbst", "Grundstück &amp; Außenbereich"),
                                  ("betonraum", "Geräumter Kellerraum")]),
]


def build_projekte():
    trail = [("./", "Start"), ("projekte.html", "Projekte")]
    graph = [dict(BUSINESS), crumbs_ld(trail)]
    groups = []
    for gname, items in GALLERY:
        lis = "".join(
            f'<li><button type="button" data-full="assets/img/{n}-lg.webp">'
            f'{img(n, "(max-width: 600px) 92vw, (max-width: 1000px) 46vw, 24vw")}<span class="sr-only"> – Großansicht öffnen</span></button></li>'
            for n, c in items)
        gid = re.sub(r"[^a-z]", "", strip(gname).lower())[:12]
        groups.append(f'<div class="gallery-group"><h3 id="g-{gid}">{gname}</h3><ul class="gallery" aria-labelledby="g-{gid}">{lis}</ul></div>')
    body = page_head(trail, "Projekte", "Einblicke in unsere Arbeit",
                     "Wohnräume, Werkstätten, Hallen und Außenflächen – unverfälschte Aufnahmen aus unserem Arbeitsalltag. Keine Stockfotos, keine nachbearbeiteten Ergebnisse.")
    body += f"""
    <section class="sec" aria-labelledby="ba-title">
      <div class="wrap split center">
        {compare("hof-metall", "hof-tor", "Gewerbehof", HOF_CAP, "(max-width: 900px) 92vw, 44vw")}
        <div>
          <p class="kicker">Vorher / Nachher</p>
          <h2 id="ba-title">Derselbe Hof, vorher und nachher.</h2>
          <p class="lead">Ziehen Sie den Regler oder nutzen Sie die Pfeiltasten, um beide Zustände zu vergleichen.</p>
          <p class="muted small">Als direkten Vergleich zeigen wir nur Aufnahmen, die nachweislich denselben Ort zeigen.</p>
        </div>
      </div>
    </section>

    <section class="sec bg-papier" aria-labelledby="ref-title">
      <div class="wrap">
        <div class="sec-head"><p class="kicker">Referenzen</p><h2 id="ref-title">Ausgewählte Aufträge</h2></div>
        <ul class="refs">
          <li><p class="r-cat">Betriebsauflösung · Insolvenz</p><h3>Schlossereibetrieb nahe Schwäbisch Gmünd</h3><p>Ankauf des Betriebs mit gesamtem Maschinen- und Fuhrpark.</p><p>Übergabe der Immobilie an den Insolvenzverwalter.</p></li>
          <li><p class="r-cat">Betriebsauflösung · Insolvenz</p><h3>Mehrmarken-Autohaus in Singen</h3><p>Im Rahmen einer Firmeninsolvenz: Ankauf der gesamten Werkstattausstattung.</p><p>Übergabe der Immobilie an den Vermieter.</p></li>
          <li><p class="r-cat">Entrümpelung · schwieriger Fall</p><h3>Wohnung unter erschwerten Bedingungen</h3><p>Entrümpelung einer Wohnung unter schwierigen Voraussetzungen.</p><p>Die Immobilie wurde anschließend über die Sparkasse zu einem guten Preis verkauft.</p></li>
        </ul>
      </div>
    </section>

    <section class="sec" aria-labelledby="gal-title">
      <div class="wrap">
        <div class="sec-head"><p class="kicker">Galerie</p><h2 id="gal-title">Eindrücke aus unseren Einsätzen</h2><p class="muted">Ein Klick auf ein Bild öffnet die Großansicht.</p></div>
        {''.join(groups)}
      </div>
    </section>
"""
    body += cta_a()
    page("projekte.html", "Projekte &amp; Referenzen: Entrümpelung und Betriebsauflösung | ReEntOpti",
         "Echte Projektbilder und Referenzen von ReEntOpti: Wohnungsentrümpelung, Betriebsauflösungen bei Firmeninsolvenz, Gewerbehof vorher und nachher.",
         graph, body, lightbox=True)


# ================================================================ ÜBER UNS
def build_ueber():
    trail = [("./", "Start"), ("ueber-uns.html", "Über uns")]
    graph = [dict(BUSINESS), crumbs_ld(trail)]
    body = page_head(trail, "Über uns", "Ein Unternehmen, das anpackt – und hinschaut.",
                     f"ReEntOpti steht für Auflösungen, Verwertungen und besondere Fundstücke aus Bad Saulgau. Inhaber des Unternehmens ist {OWNER}.",
                     image="raum-leer")
    body += f"""
    <section class="sec" aria-labelledby="name-title">
      <div class="wrap split">
        <div>
          <img src="assets/img/logo.webp" width="1173" height="418" alt="" style="width:min(22rem,85%);margin-bottom:2.5rem" loading="lazy">
          <p class="kicker">Der Name ist Programm</p>
          <h2 id="name-title">Recycling. Entsorgung. Optimierung.</h2>
          <p class="lead">ReEntOpti steht für einen Ansatz, bei dem möglichst wenig verloren geht.</p>
        </div>
        <ul class="values one-col">
          <li><h3><b>Re</b>cycling</h3><p>Was noch gut ist, bekommt ein zweites Leben – über den Ankauf, in unserem Schnäppchenkaufhaus oder online.</p></li>
          <li><h3><b>Ent</b>sorgung</h3><p>Was nicht mehr gebraucht wird, entsorgen wir sach- und fachgerecht.</p></li>
          <li><h3><b>Opti</b>mierung</h3><p>Verwertbare Gegenstände können mit Ihrem Auftrag verrechnet werden. So arbeitet der Wert Ihrer Dinge für Sie.</p></li>
        </ul>
      </div>
    </section>

    <section class="sec bg-papier" aria-labelledby="werte-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="kicker">Unsere Haltung</p>
          <h2 id="werte-title">Vertrauen ist die Grundlage jedes Auftrags.</h2>
          <p class="lead">Wer uns in seine Räume lässt, vertraut uns etwas an. Deshalb arbeiten wir mit Diskretion, Pietät, Seriosität und Fairness.</p>
        </div>
        <ul class="values">
          <li><h3>Diskretion</h3><p>Was wir sehen, bleibt unter uns. Ihre Privatsphäre ist selbstverständlich.</p></li>
          <li><h3>Pietät</h3><p>Wir gehen respektvoll mit den Dingen um, an denen Erinnerungen hängen.</p></li>
          <li><h3>Seriosität</h3><p>Kostenlose Besichtigung, klares Angebot, Räumung nach den gesetzlichen Bestimmungen.</p></li>
          <li><h3>Fairness</h3><p>Sachliche Bewertung und Wertverrechnung – damit beide Seiten zufrieden sind.</p></li>
        </ul>
      </div>
    </section>

    <section class="sec" aria-labelledby="zwei-title">
      <div class="wrap">
        <div class="sec-head"><p class="kicker">Zwei Bereiche, ein Unternehmen</p><h2 id="zwei-title">Wir räumen – und wir verkaufen weiter.</h2></div>
        <div class="two-col">
          <div>
            <div class="print">{print_fig("halle-leer", None, "(max-width: 900px) 92vw, 40vw", ar="4 / 3")}</div>
            <p style="margin-top:1.25rem">Entrümpelungen, Haushalts-, Nachlass- und Betriebsauflösungen, Antiquitäten-Ankauf und Schlüssel-Service.</p>
            <a class="textlink" href="leistungen.html">Zu den Leistungen {ARR}</a>
          </div>
          <div class="bereich-kaufhaus">
            <div class="print">{print_fig("werkstatt-hubwagen", None, "(max-width: 900px) 92vw, 40vw", ar="4 / 3")}</div>
            <p style="margin-top:1.25rem">Das Schnäppchenkaufhaus in Bad Saulgau mit wechselndem Sortiment – {BESUCH}.</p>
            <a class="textlink" href="schnaeppchenkaufhaus.html">Zum Schnäppchenkaufhaus {ARR}</a>
          </div>
        </div>
      </div>
    </section>
"""
    body += cta_a()
    page("ueber-uns.html", "Über ReEntOpti – Inhaber Andreas Jaschinski, Bad Saulgau",
         "ReEntOpti aus Bad Saulgau: Auflösungen, Verwertungen und besondere Fundstücke. Inhaber Andreas Jaschinski. Diskret, respektvoll und fair.",
         graph, body)


# ================================================================ KONTAKT
def build_kontakt():
    trail = [("./", "Start"), ("kontakt.html", "Kontakt")]
    faqs = [Q_BESICHT, Q_EINSATZ,
            ("Wie vereinbare ich einen Termin?",
             f"Am einfachsten telefonisch – die Nummern finden Sie oben auf dieser Seite. Alternativ schreiben Sie uns eine E-Mail an {MAIL}."),
            ("Kann ich ohne Termin vorbeikommen?",
             "Besichtigungen, Beratungen und Besuche im Schnäppchenkaufhaus finden nach Vereinbarung statt. Bitte melden Sie sich vorher kurz bei uns."),
            ("Was sollte ich beim ersten Anruf bereithalten?",
             "Hilfreich sind Art und Ort des Objekts, der ungefähre Umfang und Ihr gewünschter Zeitraum. Fotos können Sie gerne per E-Mail schicken – eine Besichtigung ersetzen sie meist nicht.")]
    graph = [dict(BUSINESS), crumbs_ld(trail), faq_ld(faqs),
             {"@type": "ContactPage", "@id": SITE + "kontakt.html#contact", "url": SITE + "kontakt.html", "about": {"@id": SITE + "#business"}}]
    body = page_head(trail, "Kontakt", "Sprechen Sie mit uns – persönlich.",
                     "Rufen Sie an oder schreiben Sie uns eine E-Mail. Wir beraten Sie gerne und vereinbaren einen Termin für Besichtigung, Ankauf oder Ihren Besuch im Schnäppchenkaufhaus.")
    body += f"""
    <section class="sec" aria-labelledby="wege-title">
      <div class="wrap split">
        <div class="contact-card">
          <h2 id="wege-title" style="font-size:1.6rem">So erreichen Sie uns</h2>
          <ul class="contact-lines">
            <li><span class="lbl">Telefon</span><span class="val"><a href="tel:{TEL}">{TEL_D}</a></span><span class="note">Jetzt anrufen – der schnellste Weg zu uns.</span></li>
            <li><span class="lbl">Mobil</span><span class="val"><a href="tel:{MOB}">{MOB_D}</a></span></li>
            <li><span class="lbl">E-Mail</span><span class="val"><a href="mailto:{MAIL}">{MAIL}</a></span><span class="note">Anfrage per E-Mail senden – gerne mit ein paar Eckdaten.</span></li>
            <li><span class="lbl">Fax</span><span class="val" style="font-size:1.15rem">{FAX_D}</span></li>
            <li><span class="lbl">Anschrift</span><span class="val" style="font-size:1.25rem">ReEntOpti<br>{STREET}<br>{ZIP} {CITY}</span><span class="note"><a href="{MAPS}" rel="noopener">Anfahrt planen mit Google Maps<span class="sr-only"> (externe Website)</span> ↗</a></span></li>
          </ul>
        </div>
        <div>
          <p class="kicker">Termine</p>
          <h2>Persönlich, nach Vereinbarung.</h2>
          <p class="lead">Ob Besichtigung, Beratung, Ankauf oder Kaufhaus-Besuch: Wir nehmen uns Zeit für Sie – und vereinbaren dafür vorab einen Termin.</p>
          <div class="actions">
            <a class="btn" href="tel:{TEL}">{icon("phone")}Jetzt anrufen</a>
            <a class="btn btn-line" href="mailto:{MAIL}">{icon("mail")}Anfrage per E-Mail senden</a>
          </div>
          <hr class="rule" style="margin:2.5rem 0">
          <div class="two-col" style="gap:2rem">
            <div>
              <h3>Räumen, auflösen, verwerten</h3>
              <p class="muted">Entrümpelung, Haushalts-, Nachlass- oder Betriebsauflösung, Antiquitäten-Ankauf, Schlüssel-Service.</p>
              <a class="textlink" href="tel:{TEL}">Unverbindlich Kontakt aufnehmen {ARR}</a>
            </div>
            <div class="bereich-kaufhaus">
              <h3>Stöbern und kaufen</h3>
              <p class="muted">Schnäppchenkaufhaus: <b>{BESUCH}</b>. Fragen Sie gerne vorab nach bestimmten Produkten.</p>
              <a class="textlink" href="tel:{TEL}">Besuch vereinbaren {ARR}</a>
            </div>
          </div>
        </div>
      </div>
    </section>
"""
    body += faq_block(faqs, "Gut zu wissen", bg="bg-papier")
    body += invite(title="Wir freuen uns auf Ihren Anruf.")
    page("kontakt.html", "Kontakt &amp; Anfahrt | ReEntOpti Bad Saulgau",
         f"Kontakt zu ReEntOpti in Bad Saulgau: Telefon {TEL_D}, Mobil {MOB_D}, E-Mail {MAIL}. Termine für Besichtigung, Ankauf und Kaufhaus-Besuch nach Vereinbarung.",
         graph, body)


# ================================================================ IMPRESSUM
def build_impressum():
    trail = [("./", "Start"), ("impressum.html", "Impressum")]
    body = f"""
    <section class="legal">
      <div class="wrap narrow prose">
        {crumbs(trail)}
        <h1 id="page-title">Impressum</h1>
        <h2>Angaben gemäß § 5 DDG</h2>
        <address>
          ReEntOpti<br>
          Inhaber: {OWNER}<br>
          {STREET}<br>
          {ZIP} {CITY}<br>
          Deutschland
        </address>
        <!-- LIVEGANG-BLOCKER: Rechtsform, Gewerbeanmeldung, Umsatzsteuer-ID (§ 27a UStG) von Andreas Jaschinski sowie ggf.
             erlaubnispflichtige Tätigkeiten (§ 34b GewO Versteigerer) und zuständige Aufsichtsbehörde sind noch nicht bestätigt.
             Bewusst NICHT eingetragen. Siehe docs/RELAUNCH-2026-12.md, Abschnitt 8. -->
        <h2>Kontakt</h2>
        <p>Telefon: <a href="tel:{TEL}">{TEL_D}</a><br>
          Telefax: {FAX_D}<br>
          Mobil: <a href="tel:{MOB}">{MOB_D}</a><br>
          E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
        <h2>Verantwortlich für den Inhalt</h2>
        <p>{OWNER}, Anschrift wie oben.</p>
        <p style="margin-top:3rem"><a href="datenschutz.html">Zur Datenschutzerklärung</a></p>
      </div>
    </section>
"""
    page("impressum.html", "Impressum | ReEntOpti Bad Saulgau", "Impressum von ReEntOpti, Inhaber Andreas Jaschinski, Moosheimer Straße 11, 88348 Bad Saulgau.",
         [crumbs_ld(trail)], body)


# ================================================================ DATENSCHUTZ
def build_datenschutz():
    trail = [("./", "Start"), ("datenschutz.html", "Datenschutz")]
    stand = "09.12.2026"
    body = f"""
    <section class="legal">
      <div class="wrap narrow prose">
        {crumbs(trail)}
        <h1 id="page-title">Datenschutz&shy;erklärung</h1>
        <p class="muted">Stand: {stand}</p>
        <!-- Offene Punkte sind als HTML-Kommentare mit "BESTÄTIGEN" markiert. Vor dem Livegang klären. -->
        <nav aria-label="Inhalt der Datenschutzerklärung"><ul class="toc">
          <li><a href="#verantwortlicher">Verantwortlicher</a></li><li><a href="#ueberblick">Überblick</a></li>
          <li><a href="#hosting">Aufruf der Website und Hosting</a></li><li><a href="#cookies">Cookies, Speicher, Schriftarten</a></li>
          <li><a href="#kontakt">Kontaktaufnahme</a></li><li><a href="#links">Externe Links</a></li>
          <li><a href="#auftraege">Aufträge, Ankauf und Verkauf</a></li><li><a href="#speicherdauer">Speicherdauer</a></li>
          <li><a href="#rechte">Ihre Rechte</a></li><li><a href="#aktualitaet">Aktualität</a></li>
        </ul></nav>

        <h2 id="verantwortlicher">Wer für die Datenverarbeitung verantwortlich ist</h2>
        <p>Verantwortlich im Sinne der Datenschutz-Grundverordnung (DSGVO) ist:</p>
        <address>ReEntOpti<br>Inhaber: {OWNER}<br>{STREET}<br>{ZIP} {CITY}<br>Deutschland<br>
          Telefon: <a href="tel:{TEL}">{TEL_D}</a><br>Telefax: {FAX_D}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></address>
        <p>Personenbezogene Daten sind alle Informationen, die sich auf eine identifizierte oder identifizierbare Person beziehen – etwa Name, Anschrift, E-Mail-Adresse, Telefonnummer oder IP-Adresse.</p>

        <h2 id="ueberblick">Überblick</h2>
        <div class="table-scroll" tabindex="0" role="region" aria-label="Tabelle: Verarbeitungen im Überblick"><table>
          <caption class="sr-only">Verarbeitungen im Überblick</caption>
          <thead><tr><th scope="col">Verarbeitung</th><th scope="col">Daten</th><th scope="col">Rechtsgrundlage</th><th scope="col">Empfänger</th></tr></thead>
          <tbody>
            <tr><td>Aufruf der Website (Hosting)</td><td>IP-Adresse, Zeitpunkt, aufgerufene Datei, Statuscode, Datenmenge, Referrer, Browser- und Systemangaben</td><td>Art. 6 Abs. 1 lit. f DSGVO</td><td>Hosting-Anbieter (siehe „Aufruf der Website und Hosting“)</td></tr>
            <tr><td>Kontakt per Telefon, Fax oder E-Mail</td><td>Kontaktdaten, Angaben zum Objekt, Inhalt Ihrer Anfrage</td><td>Art. 6 Abs. 1 lit. b bzw. lit. f DSGVO</td><td>E-Mail-Anbieter (WEB.DE)</td></tr>
            <tr><td>Externe Links (Kleinanzeigen, Google Maps)</td><td>erst nach Ihrem Klick, beim jeweiligen Anbieter</td><td>–</td><td>keine Übermittlung durch uns</td></tr>
            <tr><td>Aufträge, Ankauf und Verkauf</td><td>Stamm-, Objekt-, Vertrags-, Kommunikations-, Rechnungs- und Zahlungsdaten</td><td>Art. 6 Abs. 1 lit. b, c und f DSGVO</td><td>Bank; Behörden, soweit gesetzlich verpflichtend</td></tr>
          </tbody>
        </table></div>
        <p>Diese Website enthält kein Kontaktformular. Analyse-, Tracking- und Werbedienste setzen wir nicht ein.</p>

        <h2 id="hosting">Aufruf der Website und Hosting</h2>
        <p>Wenn Sie diese Website aufrufen, überträgt Ihr Browser technisch notwendig Daten an den Server, der die Seite ausliefert: IP-Adresse, Datum und Uhrzeit, angeforderte Datei, HTTP-Statuscode, übertragene Datenmenge, zuvor besuchte Seite (Referrer) sowie Angaben zu Browser und Betriebssystem.</p>
        <!-- BESTÄTIGEN (Livegang): Die Entwicklungsversion läuft auf GitHub Pages. Für die Produktionswebsite unter reentopti.de muss der
             TATSÄCHLICHE Hosting-Anbieter eingetragen werden (nicht ungeprüft "State"; Domainverwaltung ≠ Webhosting). -->
        <p>Diese Website wird derzeit über den Dienst GitHub Pages bereitgestellt. Anbieter ist GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA. GitHub verarbeitet die oben genannten Daten, um die Seite auszuliefern und den Dienst sicher zu betreiben. Wir selbst speichern keine Server-Logfiles. GitHub verarbeitet Daten auch in den USA; nach eigenen Angaben nimmt GitHub am EU-U.S. Data Privacy Framework teil. Wie lange GitHub Zugriffsdaten speichert, bestimmt GitHub selbst. Weitere Informationen: <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
        <p>Zweck ist die sichere und zuverlässige Bereitstellung der Website; Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO. Die Verbindung ist per TLS (https) verschlüsselt.</p>

        <h2 id="cookies">Cookies, lokale Speicherung und Schriftarten</h2>
        <p>Diese Website setzt keine Cookies und legt keine Daten im Local Storage oder Session Storage Ihres Browsers ab. Schriftarten, Skripte und Bilder werden ausschließlich vom eigenen Hosting geladen, nicht von externen Anbietern wie Google Fonts. Karten, Videos oder Inhalte anderer Websites sind nicht eingebunden. Da keine Informationen auf Ihrem Endgerät gespeichert oder ausgelesen werden, ist nach § 25 TDDDG keine Einwilligung erforderlich; ein Cookie-Banner ist daher nicht nötig.</p>

        <h2 id="kontakt">Kontaktaufnahme per Telefon, Fax oder E-Mail</h2>
        <p>Wenn Sie uns anrufen, ein Fax senden oder eine E-Mail schreiben, verarbeiten wir Ihre Kontaktdaten (z. B. Name, Telefonnummer, E-Mail-Adresse), gegebenenfalls Angaben zum Objekt und den Inhalt Ihrer Anfrage, um Ihr Anliegen zu bearbeiten. Die Telefon- und E-Mail-Links auf dieser Website öffnen lediglich die Telefon-App bzw. das E-Mail-Programm Ihres Geräts; über die Website selbst werden dabei keine Daten an uns übertragen.</p>
        <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn Ihre Anfrage auf einen Vertrag zielt oder einen bestehenden Vertrag betrifft, andernfalls Art. 6 Abs. 1 lit. f DSGVO (unser Interesse, Anfragen sachgerecht zu beantworten).</p>
        <!-- BESTÄTIGEN: Wird das Postfach reentopti@web.de weiterhin genutzt? -->
        <p>Empfänger Ihrer E-Mails ist der Anbieter unseres E-Mail-Postfachs: WEB.DE, ein Dienst der 1&amp;1 Mail &amp; Media GmbH, Brauerstraße 48, 76135 Karlsruhe. E-Mails werden auf dem Transportweg nicht durchgehend Ende-zu-Ende verschlüsselt; vertrauliche Inhalte sollten Sie daher nicht ungeschützt per E-Mail senden.</p>

        <h2 id="links">Externe Links</h2>
        <p>Unsere Website verlinkt auf Angebote anderer Anbieter. Diese Inhalte sind nicht eingebunden: Erst wenn Sie einen Link anklicken, verlassen Sie unsere Website, und der jeweilige Anbieter erhält die beim Aufruf üblichen Daten. Dafür ist der jeweilige Anbieter verantwortlich.</p>
        <ul>
          <li><b>Kleinanzeigen:</b> Links zu unserem Profil auf kleinanzeigen.de, betrieben von der kleinanzeigen.de GmbH, Dernburgstraße 50, 14057 Berlin. Es gilt die <a href="https://themen.kleinanzeigen.de/datenschutzerklaerung/" rel="noopener">Datenschutzerklärung von Kleinanzeigen</a>. Wenn Sie uns dort kontaktieren oder etwas kaufen, erhalten wir die Daten, die Sie uns über die Plattform mitteilen, und verarbeiten sie wie unter „Kontaktaufnahme“ und „Aufträge, Ankauf und Verkauf“ beschrieben.</li>
          <li><b>Anfahrt:</b> Links „Route planen“ zu Google Maps, betrieben von der Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Es gilt die <a href="https://policies.google.com/privacy?hl=de" rel="noopener">Datenschutzerklärung von Google</a>.</li>
        </ul>

        <h2 id="auftraege">Aufträge, Ankauf und Verkauf</h2>
        <p>Kommt es zu einem Auftrag – etwa einer Entrümpelung, Haushaltsauflösung, Nachlassverwertung oder Betriebsauflösung –, zu einem Ankauf oder einem Verkauf, verarbeiten wir die dafür erforderlichen Daten: Name und gegebenenfalls Firma, Anschrift, Kontaktdaten, Angaben zum Objekt (Anschrift, Umfang, Zugang, etwa bei einer Schlüsselübergabe, sowie Nachweise Ihrer Berechtigung), Vertragsdaten, Angaben zu angekauften oder verrechneten Gegenständen sowie Rechnungs- und Zahlungsdaten.</p>
        <p>Beim Ankauf von Wertgegenständen erheben wir außerdem die Angaben, zu deren Erhebung wir gesetzlich verpflichtet sind.</p>
        <!-- BESTÄTIGEN: Werden beim Ankauf (z. B. Altgold, Münzen gegen Barzahlung) Ausweisdaten erfasst (GwG-Schwellenwerte, Ankaufsbuch)?
             Werden bei Besichtigungen Fotos gemacht? Wie werden bei Räumungen gefundene persönliche Unterlagen behandelt? Falls ja, hier ergänzen. -->
        <p>Rechtsgrundlagen sind Art. 6 Abs. 1 lit. b DSGVO (Vertrag und vorvertragliche Maßnahmen), Art. 6 Abs. 1 lit. c DSGVO (gesetzliche Pflichten, insbesondere Buchführungs- und Aufbewahrungspflichten) und Art. 6 Abs. 1 lit. f DSGVO (Dokumentation von Geschäftsvorgängen, Geltendmachung und Abwehr von Rechtsansprüchen). Wir geben Daten nur weiter, soweit das zur Vertragsabwicklung erforderlich ist (z. B. an Banken oder bei Betriebsauflösungen an beteiligte Insolvenzverwalter oder Vermieter, soweit Sie uns damit beauftragen) oder wir gesetzlich dazu verpflichtet sind. Eine automatisierte Entscheidungsfindung einschließlich Profiling findet nicht statt.</p>

        <h2 id="speicherdauer">Speicherdauer</h2>
        <ul>
          <li><b>Zugriffsdaten beim Hosting:</b> Die Dauer bestimmt der Hosting-Anbieter (siehe „Aufruf der Website und Hosting“).</li>
          <li><b>Anfragen ohne Vertragsschluss</b> (Telefon, Fax, E-Mail, Kleinanzeigen-Nachrichten): Wir löschen sie, sobald Ihr Anliegen abschließend geklärt ist, sofern keine Aufbewahrungspflicht besteht.</li>
          <li><b>Vertragsbezogene Daten:</b> Nach Vertragsende speichern wir sie, solange gesetzliche Aufbewahrungsfristen bestehen – nach steuer- und handelsrechtlichen Vorschriften in der Regel sechs Jahre für Geschäftsbriefe und acht Jahre für Buchungsbelege, jeweils ab Ende des Kalenderjahres.</li>
          <li><b>Rechtsansprüche:</b> Soweit erforderlich, bis zum Ablauf der jeweiligen Verjährungsfrist.</li>
        </ul>

        <h2 id="rechte">Ihre Rechte</h2>
        <p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18) und Datenübertragbarkeit (Art. 20). Zur Ausübung genügt eine formlose Nachricht an die oben unter „Verantwortlicher“ genannten Kontaktdaten.</p>
        <div class="box" role="note" aria-labelledby="widerspruch">
          <h3 id="widerspruch" style="margin-top:0">Ihr Widerspruchsrecht (Art. 21 DSGVO)</h3>
          <p>Sie haben das Recht, aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit gegen die Verarbeitung Ihrer Daten Widerspruch einzulegen, soweit diese auf Art. 6 Abs. 1 lit. f DSGVO beruht. Wir verarbeiten die Daten dann nicht mehr, es sei denn, wir können zwingende schutzwürdige Gründe nachweisen, die Ihre Interessen überwiegen, oder die Verarbeitung dient der Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen.</p>
        </div>
        <p>Sie können sich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO). Für uns zuständig ist der Landesbeauftragte für den Datenschutz und die Informationsfreiheit Baden-Württemberg, Lautenschlagerstraße 20, 70173 Stuttgart, <a href="https://www.baden-wuerttemberg.datenschutz.de" rel="noopener">www.baden-wuerttemberg.datenschutz.de</a>.</p>

        <h2 id="aktualitaet">Aktualität dieser Erklärung</h2>
        <p>Wir passen diese Erklärung an, wenn sich die Website, eingesetzte Dienste oder die Rechtslage ändern. Stand: {stand}.</p>
        <p style="margin-top:3rem"><a href="impressum.html">Zum Impressum</a></p>
      </div>
    </section>
"""
    page("datenschutz.html", "Datenschutzerklärung | ReEntOpti Bad Saulgau",
         "Datenschutzerklärung von ReEntOpti: Hosting, Kontakt per Telefon und E-Mail, externe Links, Aufträge und Ihre Rechte. Keine Cookies, kein Tracking, kein Kontaktformular.",
         [crumbs_ld(trail)], body)


# ================================================================ 404, Weiterleitungen, Metadateien
def build_404():
    html = f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Seite nicht gefunden | ReEntOpti</title>
  <meta name="robots" content="noindex">
  <link rel="icon" href="/icon-32.png" type="image/png">
  <style>
    body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; padding: 2rem 1.25rem; background: #DCDFCE; color: #26221D; font: 17px/1.7 "Nunito Sans", "Segoe UI", system-ui, -apple-system, Roboto, Arial, sans-serif; }}
    main {{ max-width: 38rem; }}
    .no {{ font: 600 clamp(5rem, 20vw, 9rem)/.9 Georgia, serif; color: #469646; margin: 0 0 .5rem; }}
    h1 {{ font: 600 clamp(1.7rem, 4vw, 2.4rem)/1.15 Georgia, serif; margin: 0 0 1rem; }}
    p {{ color: #5E5950; }}
    .row {{ display: flex; flex-wrap: wrap; gap: .75rem; margin-top: 1.5rem; }}
    a {{ color: inherit; }}
    a.btn {{ display: inline-flex; align-items: center; min-height: 3rem; padding: .7rem 1.3rem; border-radius: 2px; background: #2A632D; color: #fff; font: 700 1.05rem/1.2 system-ui, sans-serif; text-decoration: none; border: 2px solid #2A632D; }}
    a.btn.line {{ background: transparent; color: #1F1B17; border-color: #1F1B17; }}
    a:focus-visible {{ outline: 3px solid #1F1B17; outline-offset: 3px; }}
  </style>
</head>
<body>
  <main>
    <p class="no" aria-hidden="true">404</p>
    <h1>Diese Seite gibt es leider nicht (mehr).</h1>
    <p>Vielleicht wurde sie verschoben. Auf der Startseite finden Sie alle Leistungen und unser Schnäppchenkaufhaus – oder Sie rufen uns einfach an.</p>
    <div class="row">
      <a class="btn" href="https://braeuerdigital.github.io/reentopti/">Zur Startseite</a>
      <a class="btn line" href="tel:{TEL}">Jetzt anrufen</a>
    </div>
  </main>
</body>
</html>
"""
    if PRODUCTION:
        html = html.replace("https://braeuerdigital.github.io/reentopti/", "/").replace('href="/icon-32.png"', 'href="/assets/img/icon-32.png"')
    else:
        html = html.replace('href="/icon-32.png"', 'href="https://braeuerdigital.github.io/reentopti/assets/img/icon-32.png"')
    write("404.html", html)


REDIRECTS = {  # alte URLs der bisherigen Kundenwebsite -> neue Seiten
    "hauhaltsaufloesungen.html": ("haushaltsaufloesungen.html", "Haushaltsauflösungen"),
    "sitemap.html": ("./", "Startseite"),
    "sonderaufgaben.html": ("leistungen.html#sonderaufgaben", "Sonderaufgaben"),
}


def build_redirects():
    for old, (new, label) in REDIRECTS.items():
        canon = SITE + ("" if new == "./" else new.split("#")[0])
        write(old, f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <title>{label} | ReEntOpti Bad Saulgau</title>
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{canon}">
  <meta http-equiv="refresh" content="0; url={new}">
</head>
<body>
  <p>Diese Seite ist umgezogen: <a href="{new}">{label} bei ReEntOpti</a></p>
</body>
</html>
""")


SITEMAP = ["index.html", "leistungen.html"] + [s["slug"] + ".html" for s in SERVICES] + [
    "schnaeppchenkaufhaus.html", "projekte.html", "ueber-uns.html", "kontakt.html", "impressum.html", "datenschutz.html"]


def build_meta():
    urls = []
    for p in SITEMAP:
        loc = SITE + ("" if p == "index.html" else p)
        urls.append(f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod></url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "\n".join(urls) + "\n</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    write("site.webmanifest", json.dumps({
        "name": "ReEntOpti – Recycling | Entsorgung | Optimierung", "short_name": "ReEntOpti", "start_url": "./",
        "display": "browser", "background_color": "#F2EDE3", "theme_color": "#F2EDE3",
        "icons": [{"src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, ensure_ascii=False, indent=2) + "\n")
    svc_lines = "\n".join(f"- [{strip(s['title'])}]({SITE}{s['slug']}.html): {strip(s['short'])}" for s in SERVICES)
    write("llms.txt", f"""# ReEntOpti – Recycling | Entsorgung | Optimierung

> ReEntOpti aus Bad Saulgau (Baden-Württemberg) übernimmt Entrümpelungen, Haushaltsauflösungen, Nachlassverwertungen und Betriebsauflösungen mit Wertverrechnung, kauft Antiquitäten und Sammlungen an und betreibt ein Schnäppchenkaufhaus (Besuch nach Vereinbarung). {EINSATZ}

## Unternehmen
- Inhaber: {OWNER}
- Adresse: {STREET}, {ZIP} {CITY}
- Telefon: {TEL_D} · Mobil: {MOB_D} · E-Mail: {MAIL}
- Termine für Besichtigung, Ankauf und Kaufhaus-Besuch nach Vereinbarung; keine festen Öffnungszeiten.

## Zwei Geschäftsbereiche
1. Räumen & Verwerten (Privatpersonen, Angehörige, Erben, Eigentümer, Unternehmen):
{svc_lines}
2. Stöbern & Kaufen: [Schnäppchenkaufhaus]({SITE}schnaeppchenkaufhaus.html) mit mehr als 1.250 m² Verkaufsfläche und wechselndem Sortiment (Maschinen, Werkzeuge, Materialien, Antiquitäten, Trödel). Besuch nach Vereinbarung. Online: {KA} (gewerblicher Anbieter, Profil aktiv seit 03.01.2015).

## Hinweise
- Wertverrechnung: Verwertbare Gegenstände können nach individueller Bewertung angerechnet werden; keine pauschal kostenlose Räumung, keine garantierte Auszahlung.
- Schlüssel-Service: Räumung ohne Anwesenheit nur nach Absprache, Beauftragung und Legitimation.

## Referenzen
- Schlossereibetrieb nahe Schwäbisch Gmünd: Ankauf mit gesamtem Maschinen- und Fuhrpark, Übergabe der Immobilie an den Insolvenzverwalter.
- Mehrmarken-Autohaus in Singen (Firmeninsolvenz): Ankauf der gesamten Werkstattausstattung, Übergabe der Immobilie an den Vermieter.

## Seiten
""" + "\n".join(f"- {SITE}{'' if p == 'index.html' else p}" for p in SITEMAP) + "\n")


if __name__ == "__main__":
    print("Modus:", "PRODUKTION (indexierbar)" if PRODUCTION else "ENTWICKLUNG (noindex)")
    build_index()
    build_leistungen()
    build_services()
    build_kaufhaus()
    build_projekte()
    build_ueber()
    build_kontakt()
    build_impressum()
    build_datenschutz()
    build_404()
    build_redirects()
    build_meta()
