#!/usr/bin/env python3
"""Erzeugt alle HTML-Seiten der ReEntOpti-Website aus gemeinsamen Bausteinen.

Aufruf (im Repo-Ordner):  python3 tools/build.py
Gemeinsame Teile (Kopf, Navigation, Footer, Kontakt-Band) werden hier gepflegt.
Datenschutz, Impressum und 404 sind eigenständige Dateien und werden NICHT erzeugt.
"""
import json
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.reentopti.de/"
TEL, TEL_D = "+4975815371070", "07581 537 10 70"
MOB, MOB_D = "+491711916049", "0171 191 60 49"
FAX_D = "07581 537 10 71"
MAIL = "reentopti@web.de"
KA = "https://www.kleinanzeigen.de/pro/reentopti"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=ReEntOpti%2C+Moosheimer+Str.+11%2C+88348+Bad+Saulgau"
YEAR = "2026"

IMG = {  # Originalmaße (Breite, Höhe)
    "abstellkammer": (1440, 1080), "autohaus-pylon": (1449, 1086), "autowerkstatt": (1448, 1086),
    "betonraum": (1440, 1080), "bibliothek": (1111, 1415), "garten-herbst": (1448, 1086),
    "garten-winter": (1448, 1086), "gewerbe-fassade": (1448, 1086), "halle-leer": (1460, 1078),
    "hof-metall": (1088, 1445), "hof-tor": (1088, 1445), "inspektion": (1448, 1086),
    "raum-leer": (1078, 1460), "retro-raum": (1448, 1086), "sammlung": (945, 1086),
    "team": (1348, 1167), "werkstatt-hubwagen": (1448, 1086),
}

ALT = {
    "abstellkammer": "Vollgestellte Abstellkammer mit Gartengeräten, Kisten und Planen",
    "autohaus-pylon": "Arbeiten an einem Werbepylon auf einem Gewerbehof, im Hintergrund ein Lastwagen",
    "autowerkstatt": "Kfz-Werkstatt mit blauen Hebebühnen, Werkbänken und Werkzeugwagen",
    "betonraum": "Vollständig geräumter Kellerraum mit Betonwänden",
    "bibliothek": "Wohnzimmer mit Bücherwand, grünen Sesseln und Stehlampe vor der Auflösung",
    "garten-herbst": "Grundstück mit Rasenfläche, Stützmauer und Bäumen im Spätherbst",
    "garten-winter": "Verwildertes, verschneites Grundstück mit Gestrüpp",
    "gewerbe-fassade": "Gewerbegebäude mit großen Hallentoren und Schaufenstern",
    "halle-leer": "Leer geräumte Halle mit rotem Fliesenboden",
    "hof-metall": "Gestapelte Metallprofile und Leitern im verschneiten Hof vor einem blauen Tor",
    "hof-tor": "Frei geräumter Hof vor einem Gebäude mit blauem Tor",
    "inspektion": "Mitarbeiter in Schutzanzug und Atemschutzmaske sichtet ein altes Bücherregal",
    "raum-leer": "Leer geräumtes Zimmer mit hellem Teppichboden",
    "retro-raum": "Leer geräumter Raum mit Holzdecke und gemusterter Tapete",
    "sammlung": "Sammlerstücke: alte Puppen, Teddybär, Madonnenfigur, Blechspielzeug, Zinnfiguren, Münzen und Ringe",
    "team": "Persönliches Beratungsgespräch am Schreibtisch im Büro von ReEntOpti",
    "werkstatt-hubwagen": "Halle mit Palettenhubwagen, Kompressoren, Maschinen und einem antiken Holzschrank",
}


def img(name, sizes="(max-width: 900px) 92vw, 45vw", alt=None, cls="", lazy=True, attrs=""):
    w, h = IMG[name]
    lg = min(w, 1440)
    src = f"assets/img/{name}-md.webp"
    srcset = f"assets/img/{name}-sm.webp 560w, assets/img/{name}-md.webp 900w, assets/img/{name}-lg.webp {lg}w"
    a = ALT[name] if alt is None else alt
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}"{load}{attrs} alt="{a}">')


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} aria-hidden="true"><use href="#i-{name}"/></svg>'


ARR = icon("arrow", "arr")

# ---------------------------------------------------------------- Leistungen
SERVICES = [
    dict(slug="entruempelungen", nav="Entrümpelungen", title="Entrümpelungen", img="inspektion", topic="Entrümpelung",
         short="Wohnungen, Häuser, Grundstücke – auch Härtefälle"),
    dict(slug="haushaltsaufloesungen", nav="Haushaltsauflösungen", title="Haushaltsauflösungen", img="bibliothek", topic="Haushaltsauflösung",
         short="Kostenlose Besichtigung und Wertverrechnung"),
    dict(slug="nachlassverwertungen", nav="Nachlassverwertung", title="Nachlassverwertung", img="retro-raum", topic="Nachlassverwertung",
         short="Mit Pietät, Diskretion und Wertverrechnung"),
    dict(slug="betriebsaufloesungen", nav="Betriebsauflösungen", title="Betriebsauflösungen", img="autowerkstatt", topic="Betriebsauflösung",
         short="Handel, Handwerk und Industrie – auch bei Insolvenz"),
    dict(slug="antiquitaeten-ankauf", nav="Antiquitäten-Ankauf", title="Antiquitäten-Ankauf", img="sammlung", topic="Antiquitäten-Ankauf",
         short="Barzahlung nach ehrlicher, sachlicher Bewertung"),
    dict(slug="recycling-entsorgung", nav="Recycling &amp; Entsorgung", title="Recycling &amp; Entsorgung", img="hof-metall", topic="Recycling &amp; Entsorgung",
         short="Entsorgung aller Art – sach- und fachgerecht"),
    dict(slug="schnaeppchenkaufhaus", nav="Schnäppchenkaufhaus", title="Schnäppchenkaufhaus", img="werkstatt-hubwagen", topic="Schnäppchenkaufhaus",
         short="Mehr als 1.250 m² Verkaufsfläche – und online"),
]
SVC = {s["slug"]: s for s in SERVICES}

NAV = [
    ("leistungen.html", "Leistungen"),
    ("antiquitaeten-ankauf.html", "Ankauf"),
    ("schnaeppchenkaufhaus.html", "Kaufhaus"),
    ("projekte.html", "Projekte"),
    ("ueber-uns.html", "Über uns"),
    ("kontakt.html", "Kontakt"),
]

SPRITE = """  <svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
    <symbol id="i-phone" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></symbol>
    <symbol id="i-arrow" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14M13 6l6 6-6 6"/></symbol>
    <symbol id="i-ext" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M7 17 17 7M8 7h9v9"/></symbol>
    <symbol id="i-plus" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 5v14M5 12h14"/></symbol>
    <symbol id="i-mail" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></g></symbol>
    <symbol id="i-pin" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></g></symbol>
    <symbol id="i-check" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" d="m5 12.5 4.5 4.5L19 7.5"/></symbol>
    <symbol id="i-gavel" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="m14.5 12.5-8 8a2.1 2.1 0 0 1-3-3l8-8"/><path d="m16 16 6-6M8 8l6-6M9 7l8 8M21 11l-8-8"/></g></symbol>
    <symbol id="i-left" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M15 18l-6-6 6-6"/></symbol>
    <symbol id="i-right" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M9 18l6-6-6-6"/></symbol>
    <symbol id="i-close" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M6 6l12 12M18 6 6 18"/></symbol>
    <symbol id="i-drag" viewBox="0 0 24 24"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M8 7l-5 5 5 5M16 7l5 5-5 5M3 12h18"/></symbol>
    <symbol id="i-key" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="7.5" cy="15.5" r="5.5"/><path d="m21 2-9.6 9.6M15.5 7.5l3 3L22 7l-3-3"/></g></symbol>
  </svg>"""

BUSINESS = {
    "@type": ["LocalBusiness", "Store"],
    "@id": SITE + "#business",
    "name": "ReEntOpti",
    "alternateName": "ReEntOpti – Recycling | Entsorgung | Optimierung",
    "description": "Entrümpelungen, Haushaltsauflösungen, Nachlassverwertungen und Betriebsauflösungen mit Wertverrechnung, Antiquitäten-Ankauf, Recycling und Entsorgung sowie ein Schnäppchenkaufhaus mit mehr als 1.250 m² Verkaufsfläche in Bad Saulgau.",
    "url": SITE,
    "logo": SITE + "assets/img/logo-full-light.png",
    "image": SITE + "assets/img/og-image.jpg",
    "telephone": "+49 7581 5371070",
    "faxNumber": "+49 7581 5371071",
    "email": MAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "Moosheimer Straße 11", "postalCode": "88348",
                "addressLocality": "Bad Saulgau", "addressRegion": "Baden-Württemberg", "addressCountry": "DE"},
    "hasMap": MAPS.replace("&amp;", "&"),
    "sameAs": [KA],
    "founder": {"@type": "Person", "name": "Wolfgang Jaschinski", "jobTitle": "Inhaber, zugelassener Auktionator und Versteigerer"},
    "vatID": "DE203910816",
    "paymentAccepted": "Bargeld",
    "knowsAbout": ["Entrümpelung", "Haushaltsauflösung", "Nachlassverwertung", "Betriebsauflösung",
                   "Antiquitäten-Ankauf", "Versteigerung", "Recycling", "Entsorgung"],
}


def jsonld(graph):
    return ('  <script type="application/ld+json">\n' +
            json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2) +
            "\n  </script>\n")


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}


def strip(html):
    import re
    return re.sub(r"<[^>]+>", "", html).replace("&amp;", "&").replace("&nbsp;", " ")


def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": strip(n), "item": SITE + (u if u != "./" else "")}
        for i, (u, n) in enumerate(trail)]}


# ---------------------------------------------------------------- Rahmen
def head(title, desc, path, graph, og_title=None):
    canon = SITE + ("" if path == "index.html" else path)
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <link rel="canonical" href="{canon}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#0e1011">
  <meta name="geo.region" content="DE-BW">
  <meta name="geo.placename" content="Bad Saulgau">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="de_DE">
  <meta property="og:site_name" content="ReEntOpti">
  <meta property="og:title" content="{og_title or title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}assets/img/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/icon-32.png" sizes="32x32" type="image/png">
  <link rel="apple-touch-icon" href="assets/img/icon-180.png">
  <link rel="manifest" href="site.webmanifest">
  <link rel="preload" href="assets/fonts/heros-cn-700.woff" as="font" type="font/woff" crossorigin>
  <link rel="preload" href="assets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin>
  <link rel="stylesheet" href="assets/css/main.css">
  <script>document.documentElement.classList.add('js')</script>
{jsonld(graph)}</head>
"""


def header(active):
    def cur(href):
        return ' aria-current="page"' if href == active else ""
    sub = "".join(f'<li><a href="{s["slug"]}.html"{cur(s["slug"] + ".html")}>{s["nav"]}</a></li>' for s in SERVICES)
    items = []
    for href, label in NAV:
        if href == "leistungen.html":
            is_cur = active == href or active in [s["slug"] + ".html" for s in SERVICES[:6]]
            c = ' aria-current="page"' if is_cur else ""
            items.append(f'<li class="has-sub"><a href="{href}"{c}>{label}</a><div class="sub"><ul>{sub}</ul></div></li>')
        else:
            items.append(f'<li><a href="{href}"{cur(href)}>{label}</a></li>')
    mm = []
    for href, label in NAV:
        mm.append(f'<li><a href="{href}">{label}</a></li>')
        if href == "leistungen.html":
            mm.append('<li class="mm-sub-wrap" style="counter-increment:none;border:0">' +
                      '<div class="mm-sub">' + "".join(f'<a href="{s["slug"]}.html">{s["nav"]}</a>' for s in SERVICES[:6]) + '</div></li>')
    return f"""<body>
  <a class="skip-link" href="#main">Zum Inhalt springen</a>
{SPRITE}

  <header class="site-header" id="top">
    <div class="wrap bar">
      <a class="brand" href="./" aria-label="ReEntOpti – zur Startseite">
        <img src="assets/img/logo-dark.webp" width="600" height="156" alt="ReEntOpti">
      </a>
      <nav class="nav" aria-label="Hauptnavigation">
        <ul>
          {''.join(items)}
        </ul>
      </nav>
      <div class="head-cta">
        <a class="head-phone" href="tel:{TEL}" aria-label="Anrufen: {TEL_D}">{icon("phone")}<span class="num">{TEL_D}</span></a>
        <a class="btn" href="kontakt.html">Anfrage stellen</a>
        <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Menü öffnen"><span></span></button>
      </div>
    </div>
  </header>

  <div class="mobile-menu" id="mobile-menu">
    <nav aria-label="Mobile Navigation">
      <ol>
        {''.join(mm)}
      </ol>
    </nav>
    <div class="mm-contact">
      <a class="btn" href="tel:{TEL}">{icon("phone")}{TEL_D}</a>
      <a class="btn btn-ghost" href="mailto:{MAIL}">{icon("mail")}{MAIL}</a>
    </div>
  </div>
"""


def cta_band(topic=None, title="Reden wir über<br><span class=\"accent\">Ihr Objekt.</span>"):
    q = f"?thema={quote(strip(topic))}" if topic else ""
    return f"""
    <section class="cta-band" aria-labelledby="cta-title">
      <div class="wrap cta-grid">
        <div>
          <p class="eyebrow rv">Kostenlos &amp; unverbindlich</p>
          <h2 class="rv" id="cta-title" style="--d:.1s;margin-top:1.2rem">{title}</h2>
          <a class="bigtel rv" style="--d:.2s" href="tel:{TEL}" aria-label="Jetzt anrufen: {TEL_D}">{TEL_D}</a>
        </div>
        <div class="cta-side rv" style="--d:.25s">
          <a class="btn" href="kontakt.html{q}#anfrage">Anfrage stellen {ARR}</a>
          <a class="btn btn-ghost" href="tel:{MOB}">{icon("phone")}Mobil: {MOB_D}</a>
          <a class="btn btn-ghost" href="mailto:{MAIL}">{icon("mail")}{MAIL}</a>
          <p>Moosheimer Str. 11 · 88348 Bad Saulgau · Besichtigung und Angebot kostenlos</p>
        </div>
      </div>
    </section>
"""


def footer():
    svc = "".join(f'<li><a href="{s["slug"]}.html">{s["nav"]}</a></li>' for s in SERVICES)
    return f"""
  <footer class="site-footer">
    <div class="wrap">
      <div class="foot-grid">
        <div>
          <img src="assets/img/logo-full-dark.webp" width="1166" height="414" loading="lazy" alt="ReEntOpti – Recycling | Entsorgung | Optimierung">
          <p>Entrümpelungen, Haushaltsauflösungen, Nachlassverwertungen und Betriebsauflösungen mit Wertverrechnung – aus Bad Saulgau.</p>
        </div>
        <div>
          <h2>Leistungen</h2>
          <ul>{svc}</ul>
        </div>
        <div>
          <h2>Kontakt</h2>
          <ul>
            <li><a href="tel:{TEL}">{TEL_D}</a></li>
            <li><a href="tel:{MOB}">{MOB_D}</a></li>
            <li><a href="mailto:{MAIL}">{MAIL}</a></li>
            <li>Moosheimer Str. 11<br>88348 Bad Saulgau</li>
            <li><a href="{KA}" target="_blank" rel="noopener">Kleinanzeigen-Shop ↗</a></li>
          </ul>
        </div>
        <div>
          <h2>Unternehmen</h2>
          <ul>
            <li><a href="ueber-uns.html">Über uns</a></li>
            <li><a href="projekte.html">Projekte</a></li>
            <li><a href="kontakt.html">Kontakt &amp; FAQ</a></li>
            <li><a href="impressum.html">Impressum</a></li>
            <li><a href="datenschutz.html">Datenschutz</a></li>
          </ul>
        </div>
      </div>
      <p class="foot-word" aria-hidden="true"><b>Re</b>Ent<b>Opti</b></p>
      <div class="foot-bottom">
        <span>© <span data-year>{YEAR}</span> ReEntOpti · Inhaber Wolfgang Jaschinski</span>
        <a href="#top">Nach oben ↑</a>
      </div>
    </div>
  </footer>

  <div class="actionbar" aria-label="Schnellkontakt">
    <a class="btn" href="tel:{TEL}">{icon("phone")}Anrufen</a>
    <a class="btn btn-ghost" href="kontakt.html#anfrage">Anfrage</a>
  </div>
"""


LIGHTBOX = f"""
  <dialog class="lightbox" id="lightbox" aria-label="Bildansicht">
    <div class="lb-top"><span class="lb-count"></span><button class="lb-btn lb-close" type="button" aria-label="Schließen">{icon("close")}</button></div>
    <div class="lb-stage">
      <button class="lb-btn lb-prev" type="button" aria-label="Vorheriges Bild">{icon("left")}</button>
      <img alt="">
      <button class="lb-btn lb-next" type="button" aria-label="Nächstes Bild">{icon("right")}</button>
    </div>
    <p class="lb-cap"></p>
  </dialog>
"""


def end(cycle=False, lightbox=False):
    s = LIGHTBOX if lightbox else ""
    if cycle:
        s += '  <script src="assets/js/cycle.js" defer></script>\n'
    s += '  <script src="assets/js/main.js" defer></script>\n</body>\n</html>\n'
    return s


def page_hero(trail, eyebrow, h1, lead, image=None, caption=None, actions=None, facts=None):
    cr = []
    for i, (u, n) in enumerate(trail):
        if i == len(trail) - 1:
            cr.append(f'<li><span aria-current="page">{n}</span></li>')
        else:
            cr.append(f'<li><a href="{u}">{n}</a></li>')
    fig = ""
    if image:
        cap = f"<figcaption>{caption}</figcaption>" if caption else ""
        fig = f'<figure class="fade" style="--d:.5s">{img(image, "(max-width: 900px) 92vw, 40vw", lazy=False)}{cap}</figure>'
    act = f'<div class="hero-actions fade" style="--d:.45s">{actions}</div>' if actions else ""
    fa = ""
    if facts:
        fa = '<ul class="facts fade" style="--d:.6s">' + "".join(f"<li>{icon('check')}{f}</li>" for f in facts) + "</ul>"
    return f"""
    <section class="page-hero" aria-labelledby="page-title">
      <div class="wrap page-hero-grid{'' if image else ' solo'}">
        <div>
          <nav class="crumbs fade" style="--d:.05s" aria-label="Brotkrumen"><ol>{''.join(cr)}</ol></nav>
          <p class="eyebrow fade" style="--d:.15s;margin-top:2rem">{eyebrow}</p>
          <h1 id="page-title"><span class="line"><span style="--d:.2s">{h1}</span></span></h1>
          <p class="lead fade" style="--d:.35s">{lead}</p>
          {act}
          {fa}
        </div>
        {fig}
      </div>
    </section>
"""


def std_actions(topic):
    return (f'<a class="btn" href="kontakt.html?thema={quote(strip(topic))}#anfrage">Kostenlose Besichtigung anfragen {ARR}</a>'
            f'<a class="btn btn-ghost" href="tel:{TEL}">{icon("phone")}{TEL_D}</a>')


def faq_html(items, light=True):
    out = []
    for q, a in items:
        out.append(f'<details class="rv"><summary>{q}</summary><div class="ans"><p>{a}</p></div></details>')
    return "\n".join(out)


def faq_section(items, title="Häufige Fragen", sub="Ihre Frage ist nicht dabei? Rufen Sie einfach an – wir nehmen uns Zeit."):
    return f"""
    <section class="light sec faq" id="faq" aria-labelledby="faq-title">
      <div class="wrap faq-grid">
        <div class="sticky">
          <p class="eyebrow rv">FAQ</p>
          <h2 class="h-m rv" id="faq-title" style="--d:.1s;margin:1.2rem 0 1.2rem">{title}</h2>
          <p class="lead rv" style="--d:.2s">{sub}</p>
          <a class="btn btn-dark rv" style="--d:.3s" href="tel:{TEL}">{icon("phone")}{TEL_D}</a>
        </div>
        <div>
{faq_html(items)}
        </div>
      </div>
    </section>
"""


def more_services(exclude):
    links = "".join(
        f'<a href="{s["slug"]}.html"><span>{s["title"]}<small>{s["short"]}</small></span>{icon("arrow")}</a>'
        for s in SERVICES if s["slug"] != exclude)
    return f"""
    <section class="light sec" style="padding-top:0" aria-labelledby="more-title">
      <div class="wrap">
        <p class="eyebrow rv">Alles aus einer Hand</p>
        <h2 class="h-m rv" id="more-title" style="margin:1.2rem 0 2rem">Weitere Leistungen</h2>
        <div class="more rv">{links}</div>
      </div>
    </section>
"""


def compare(before, after, ratio, label, caption_l, caption_r, sizes, d=0):
    return f"""<figure class="compare rv" style="--d:{d}s">
            <div class="ba" style="aspect-ratio: {ratio}">
              {img(before, sizes, alt="Vorher: " + ALT[before])}
              <div class="after">{img(after, sizes, alt="Nachher: " + ALT[after])}</div>
              <span class="handle" aria-hidden="true"></span>
              <span class="lbl l" aria-hidden="true">Vorher</span>
              <span class="lbl r" aria-hidden="true">Nachher</span>
              <input type="range" min="0" max="100" value="50" aria-label="Vorher-Nachher-Vergleich {label}: Regler nach rechts zeigt mehr Vorher, nach links mehr Nachher">
            </div>
            <figcaption><b>{caption_l}</b><span>{caption_r}</span></figcaption>
          </figure>"""


def proc(steps):
    return '<ol class="proc rv">' + "".join(f"<li><h3>{t}</h3><p>{p}</p></li>" for t, p in steps) + "</ol>"


STD_STEPS = [
    ("Anfrage", "Rufen Sie an oder schreiben Sie uns – gern auch nur mit ein paar Eckdaten."),
    ("Kostenlose Besichtigung", "Wir sehen uns das Objekt an und prüfen, was noch Wert hat."),
    ("Angebot", "Sie erhalten ein kostenloses, unverbindliches Angebot – Wertgegenstände werden verrechnet."),
    ("Räumung &amp; Übergabe", "Wir räumen nach Ihren Vorgaben, entsorgen fachgerecht und übergeben das Objekt."),
]


def svc_jsonld(slug, name, desc, trail, faqs):
    g = [
        {"@type": "Service", "@id": SITE + slug + ".html#service", "name": name, "description": desc,
         "serviceType": name, "provider": {"@id": SITE + "#business"},
         "url": SITE + slug + ".html"},
        dict(BUSINESS),
        crumbs_ld(trail),
    ]
    if faqs:
        g.append(faq_ld(faqs))
    return g


def write(name, html):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("geschrieben:", name)


# ================================================================ STARTSEITE
def build_index():
    cards = []
    for i, s in enumerate(SERVICES[:6]):
        cards.append(f"""<a class="card tilt rv" style="--d:{i * 0.06:.2f}s" href="{s['slug']}.html">
            {img(s['img'], '(max-width: 600px) 92vw, (max-width: 980px) 46vw, 30vw', alt='')}
            <span class="c-arrow" aria-hidden="true">{icon('arrow')}</span>
            <span class="c-body"><h3>{s['title']}</h3><p>{s['short']}</p></span>
          </a>""")
    faqs_short = []
    graph = [dict(BUSINESS), {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "ReEntOpti",
                              "inLanguage": "de-DE", "publisher": {"@id": SITE + "#business"}}]
    graph[0]["hasOfferCatalog"] = {"@type": "OfferCatalog", "name": "Leistungen", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": strip(s["title"]), "url": SITE + s["slug"] + ".html"}}
        for s in SERVICES]}
    html = head("Entrümpelung &amp; Haushaltsauflösung in Bad Saulgau | ReEntOpti",
                "ReEntOpti aus Bad Saulgau: Entrümpelungen, Haushaltsauflösungen, Nachlassverwertung und Betriebsauflösungen mit Wertverrechnung. Antiquitäten-Ankauf gegen Barzahlung. Kostenlose Besichtigung – Tel. 07581 537 10 70.",
                "index.html", graph, og_title="ReEntOpti – Raum schaffen. Werte erhalten.")
    html += header("index.html")
    html += f"""
  <main id="main">

    <section class="hero" aria-labelledby="hero-title">
      <canvas class="hero-canvas" aria-hidden="true"></canvas>
      <div class="hero-orbit" aria-hidden="true">
        <span><b>Re</b>cycling</span>
        <span><b>Ent</b>sorgung</span>
        <span><b>Opti</b>mierung</span>
      </div>
      <div class="wrap hero-inner">
        <div class="hero-copy">
          <p class="eyebrow fade" style="--d:.1s">Entrümpelung · Haushaltsauflösung · Verwertung</p>
          <h1 class="h-xl" id="hero-title">
            <span class="line"><span style="--d:.15s">Raum schaffen.</span></span>
            <span class="line"><span class="accent" style="--d:.3s">Werte erhalten.</span></span>
          </h1>
          <p class="lead fade" style="--d:.55s">Wir räumen Wohnungen, Häuser, Grundstücke und ganze Betriebe in Bad Saulgau – diskret, fair und fachgerecht. Was noch Wert hat, verrechnen wir mit Ihrem Auftrag.</p>
          <div class="hero-actions fade" style="--d:.7s">
            <a class="btn" href="kontakt.html#anfrage">Kostenlose Besichtigung anfragen {ARR}</a>
            <a class="btn btn-ghost" href="tel:{TEL}">{icon('phone')}{TEL_D}</a>
          </div>
          <ul class="hero-proof fade" style="--d:.9s">
            <li><strong>Kostenlos &amp; unverbindlich</strong>Beratung, Besichtigung und Angebot</li>
            <li><strong>Mit Wertverrechnung</strong>Wert- und Gebrauchsgegenstände werden angerechnet</li>
            <li><strong>Vom Fachmann</strong>Zugelassener Auktionator &amp; Versteigerer</li>
          </ul>
        </div>
        <div class="hero-card fade" style="--d:1.1s">
          <figure>
            <img src="assets/img/team-sm.webp" srcset="assets/img/team-sm.webp 560w, assets/img/team-md.webp 900w" sizes="300px" width="1348" height="1167" alt="{ALT['team']}">
            <figcaption><small>Persönlich vor Ort</small>Diskret. Seriös. Fair.</figcaption>
          </figure>
        </div>
      </div>
      <div class="hero-meta" aria-hidden="true">
        <a class="scroll-cue" href="#leistungen" tabindex="-1"><i></i>Scrollen</a>
        <span class="coords">Bad Saulgau · 48,02° N · 9,50° O</span>
      </div>
    </section>

    <section class="light sec" id="leistungen" aria-labelledby="leistungen-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow rv">Leistungen</p>
          <h2 class="h-l rv" id="leistungen-title" style="--d:.1s">Vom Keller bis<br>zum Dachboden.</h2>
          <p class="lead rv" style="--d:.2s">Ob einzelne Wohnung oder komplette Produktionsstätte: Sie bekommen alles aus einer Hand.</p>
        </div>
        <div class="cards">
          {''.join(cards)}
        </div>
        <div class="cards-foot rv">
          <p>Etwas Besonderes? Auch Sonderaufgaben übernehmen wir auf Anfrage.</p>
          <a class="btn btn-ghost" href="leistungen.html" style="--fg:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line-l)">Alle Leistungen im Überblick {ARR}</a>
        </div>
      </div>
    </section>

    <section class="dark sec" id="vorher-nachher" aria-labelledby="ba-title">
      <div class="wrap ba-split">
        {compare('abstellkammer', 'betonraum', '4 / 3', 'Abstellkammer', 'Abstellkammer', 'Komplett geräumt', '(max-width: 900px) 92vw, 58vw')}
        <div>
          <p class="eyebrow rv">Vorher / Nachher</p>
          <h2 class="h-l rv" id="ba-title" style="--d:.1s">Der Unterschied <span class="accent">auf einen Blick.</span></h2>
          <p class="lead rv" style="--d:.2s">Echte Aufnahmen aus unseren Einsätzen – ziehen Sie den Regler.</p>
          <a class="btn btn-ghost rv" style="--d:.3s" href="projekte.html">Alle Projekte ansehen {ARR}</a>
        </div>
      </div>
    </section>

    <section class="keyserv sec" id="schluessel-service" aria-labelledby="key-title">
      <svg class="big-key" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-key"/></svg>
      <div class="wrap">
        <div class="keyserv-head">
          <div>
            <p class="eyebrow rv">Schlüssel-Service</p>
            <h2 class="h-l rv" style="--d:.1s" id="key-title">Sie müssen nicht<br>vor Ort sein.</h2>
          </div>
          <p class="lead rv" style="--d:.2s">Sie wohnen weit weg, haben keine Zeit – oder der Abschied fällt schwer? Auf Wunsch läuft die Räumung komplett kontaktlos.</p>
        </div>
        <ol class="steps" id="steps">
          <li class="rv"><h3>Schlüssel einwerfen</h3><p>Sie werfen den Schlüssel bei uns in der Moosheimer Str. 11 in Bad Saulgau in den Briefkasten.</p></li>
          <li class="rv" style="--d:.1s"><h3>Besichtigung &amp; Angebot</h3><p>Wir besichtigen das Objekt und erstellen Ihnen ein Angebot.</p></li>
          <li class="rv" style="--d:.2s"><h3>Räumung nach Vorgabe</h3><p>Wir räumen exakt nach Ihren Vorgaben – Wertgegenstände werden verrechnet.</p></li>
          <li class="rv" style="--d:.3s"><h3>Abnahme</h3><p>Zum Abschluss nehmen Sie das geräumte Objekt ab.</p></li>
        </ol>
        <div class="keyserv-cta rv">
          <a class="btn btn-white" href="kontakt.html?thema=Schl%C3%BCssel-Service#anfrage">Schlüssel-Service anfragen {ARR}</a>
        </div>
      </div>
    </section>

    <section class="light sec" id="kaufhaus" aria-labelledby="kaufhaus-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow rv">Kaufen statt wegwerfen</p>
          <h2 class="h-l rv" id="kaufhaus-title" style="--d:.1s">Stöbern – vor Ort<br>und online.</h2>
          <p class="lead rv" style="--d:.2s">Was wir verwerten, findet ein neues Zuhause: in unserem Schnäppchenkaufhaus in Bad Saulgau und in unserem Kleinanzeigen-Shop.</p>
        </div>
        <div class="duo">
          <a class="panel img tilt rv" href="schnaeppchenkaufhaus.html" style="text-decoration:none">
            {img('werkstatt-hubwagen', '(max-width: 900px) 92vw, 52vw', alt='')}
            <span class="big">1.250<sup> m²</sup></span>
            <h3>Schnäppchenkaufhaus</h3>
            <p>Mehr als 1.250 m² Verkaufsfläche: Maschinen, Werkzeuge, Antikes und hochwertiger Trödel – zu moderaten Preisen.</p>
            <span class="btn btn-white">Zum Kaufhaus {ARR}</span>
          </a>
          {ka_panel()}
        </div>
      </div>
    </section>

    <section class="light sec" style="padding-top:0" id="ueber-uns" aria-labelledby="about-title">
      <div class="wrap about-compact">
        <div class="frame rv">{img('team', '(max-width: 900px) 92vw, 42vw')}</div>
        <div>
          <p class="eyebrow rv">Über uns</p>
          <h2 class="h-l rv" id="about-title" style="--d:.1s;margin:1.2rem 0 1.4rem">Hinter jedem Auftrag steht ein Mensch.</h2>
          <p class="lead rv" style="--d:.2s">Seit vielen Jahren genießen wir das volle Vertrauen unserer Auftraggeber. Inhaber Wolfgang Jaschinski ist zugelassener Auktionator und Versteigerer.</p>
          <ul class="vchips rv" style="--d:.25s"><li>Diskretion</li><li>Pietät</li><li>Seriosität</li><li>Fairness</li></ul>
          <a class="btn btn-dark rv" style="--d:.3s" href="ueber-uns.html">Mehr über ReEntOpti {ARR}</a>
        </div>
      </div>
    </section>
"""
    html += cta_band()
    html += "  </main>\n" + footer() + end(cycle=True)
    write("index.html", html)


def ka_panel(cls="rv", d=".1s"):
    return f"""<div class="panel ka {cls}" style="--d:{d}">
            <div class="ka-top">
              <span class="ka-mark"><i></i>Online-Shop</span>
              <span class="ka-since">seit<b>2015</b></span>
            </div>
            <div>
              <h3>Unser Shop auf Kleinanzeigen</h3>
              <p style="margin-top:.8rem">Als gewerblicher Anbieter verkaufen wir auf Kleinanzeigen – vor allem Maschinen, Ersatzteile, Werkzeuge und Betriebsausstattung aus Verwertungen.</p>
              <ul class="chips" aria-label="Schwerpunkte im Shop">
                <li class="tag">Maschinen &amp; Anlagen</li><li class="tag">Ersatzteile</li><li class="tag">Werkzeuge</li><li class="tag">Betriebsausstattung</li>
              </ul>
            </div>
            <div>
              <a class="btn" href="{KA}" target="_blank" rel="noopener">Zum Kleinanzeigen-Shop {icon('ext')}</a>
              <p class="ka-note" style="margin-top:.8rem">Externer Link zu kleinanzeigen.de – das aktuelle Angebot wechselt laufend.</p>
            </div>
          </div>"""


# ================================================================ LEISTUNGEN (Übersicht)
def build_leistungen():
    rows = []
    for i, s in enumerate(SERVICES):
        rows.append(f"""<a class="svc-row rv" href="{s['slug']}.html" data-img="{s['img']}">
            <span class="svc-title">{s['title']}</span>
            <span class="svc-sub">{s['short']}</span>
            <span class="svc-icon" aria-hidden="true">{icon('arrow')}</span>
          </a>""")
    trail = [("./", "Start"), ("leistungen.html", "Leistungen")]
    graph = [dict(BUSINESS), crumbs_ld(trail),
             {"@type": "ItemList", "name": "Leistungen von ReEntOpti", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "name": strip(s["title"]), "url": SITE + s["slug"] + ".html"}
                 for i, s in enumerate(SERVICES)]}]
    html = head("Leistungen: Entrümpelung, Haushaltsauflösung, Verwertung | ReEntOpti Bad Saulgau",
                "Alle Leistungen von ReEntOpti in Bad Saulgau: Entrümpelungen, Haushaltsauflösungen, Nachlassverwertung, Betriebsauflösungen, Antiquitäten-Ankauf, Recycling und Entsorgung, Schnäppchenkaufhaus.",
                "leistungen.html", graph)
    html += header("leistungen.html")
    html += "  <main id=\"main\">\n"
    html += page_hero(trail, "Leistungen", "Alles aus einer Hand.",
                      "Vom einzelnen Keller bis zur kompletten Produktionsstätte: Wir räumen, bewerten, verwerten und entsorgen – und verrechnen, was noch Wert hat.",
                      facts=["Kostenlose Besichtigung", "Kostenloses Angebot", "Wertverrechnung", "Zugelassener Auktionator"])
    html += f"""
    <section class="light sec services" aria-labelledby="idx-title">
      <div class="wrap">
        <h2 class="sr-only" id="idx-title">Leistungsübersicht</h2>
        <div class="svc-list">
          {''.join(rows)}
        </div>
      </div>
      <div class="svc-preview" aria-hidden="true"></div>
    </section>

    <section class="dark sec" id="sonderaufgaben" aria-labelledby="sonder-title">
      <div class="wrap split center">
        <div>
          <p class="eyebrow rv">Sonderaufgaben</p>
          <h2 class="h-l rv" id="sonder-title" style="--d:.1s">Passt in keine<br><span class="accent">Schublade?</span></h2>
        </div>
        <div class="prose">
          <p class="lead rv">Nicht jede Aufgabe lässt sich einer Kategorie zuordnen. Schildern Sie uns Ihr Anliegen – wir sagen Ihnen ehrlich, ob und wie wir helfen können.</p>
          <div class="hero-actions rv" style="--d:.1s">
            <a class="btn" href="kontakt.html?thema=Sonderaufgabe#anfrage">Anliegen schildern {ARR}</a>
            <a class="btn btn-ghost" href="tel:{TEL}">{icon('phone')}{TEL_D}</a>
          </div>
        </div>
      </div>
    </section>
"""
    html += cta_band()
    html += "  </main>\n" + footer() + end()
    write("leistungen.html", html)


# ================================================================ LEISTUNGSSEITEN
def service_page(slug, title_tag, desc, h1, lead, body, faqs, steps=STD_STEPS, caption=None, svc_name=None,
                 hero_img=None, eyebrow="Leistung", actions=None):
    s = SVC[slug]
    trail = [("./", "Start"), ("leistungen.html", "Leistungen"), (slug + ".html", s["nav"])]
    graph = svc_jsonld(slug, svc_name or strip(s["title"]), strip(desc), trail, faqs)
    html = head(title_tag, desc, slug + ".html", graph)
    html += header(slug + ".html")
    html += "  <main id=\"main\">\n"
    html += page_hero(trail, eyebrow, h1, lead, image=hero_img or s["img"], caption=caption,
                      actions=actions or std_actions(s["topic"]))
    html += body
    if steps:
        html += f"""
    <section class="light sec" aria-labelledby="ablauf-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow rv">Ablauf</p>
          <h2 class="h-l rv" id="ablauf-title" style="--d:.1s">So einfach geht's.</h2>
          <p class="lead rv" style="--d:.2s">Klare Schritte, ein Ansprechpartner – und Sie wissen jederzeit, woran Sie sind.</p>
        </div>
        {proc(steps)}
      </div>
    </section>
"""
    if faqs:
        html += faq_section(faqs, title=f"Fragen zu {s['nav']}")
    html += more_services(slug)
    html += cta_band(topic=s["topic"])
    html += "  </main>\n" + footer() + end()
    write(slug + ".html", html)


def build_services():
    # ---------- Entrümpelungen
    body = f"""
    <section class="light sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="eyebrow rv">Leistungsumfang</p>
          <h2 class="h-l rv" id="umfang-title" style="--d:.1s">Geringer Aufwand.<br><span class="accent">Hoher Erfolg.</span></h2>
          <ul class="check-list rv" style="--d:.2s">
            <li>Entrümpelung von Wohnungen, Häusern und Grundstücken</li>
            <li>Auch Härtefälle – etwa Messie-Wohnungen oder nach Mietnomaden</li>
            <li>Kostenlose Beratung und kostenloses Angebot</li>
            <li>Fachmännische Räumung unter Beachtung aller gesetzlichen Bestimmungen</li>
            <li>Sach- und fachgerechte Entsorgung</li>
            <li>Vorhandene Wert- und Gebrauchsgegenstände werden verrechnet</li>
          </ul>
          <div class="note-box rv"><b>Aus der Praxis</b>Eine Wohnungsentrümpelung unter erschwerten Bedingungen – anschließend wurde die Immobilie über die Sparkasse zu einem guten Preis verkauft.</div>
        </div>
        <div>
          {compare('abstellkammer', 'betonraum', '4 / 3', 'Abstellkammer', 'Abstellkammer', 'Komplett geräumt', '(max-width: 900px) 92vw, 45vw')}
          <p class="compare-hint rv" style="color:var(--muted-l)">{icon('drag')}Regler ziehen zum Vergleichen</p>
        </div>
      </div>
    </section>
"""
    faqs = [
        ("Was kostet die Besichtigung?", "Nichts. Beratung, Besichtigung und Angebot sind bei uns kostenlos und unverbindlich."),
        ("Übernehmen Sie auch Messie-Wohnungen?", "Ja. Wir übernehmen auch Härtefälle wie Messie-Wohnungen oder Wohnungen nach Mietnomaden – unter Beachtung aller gesetzlichen Bestimmungen und mit sach- und fachgerechter Entsorgung."),
        ("Werden Wertgegenstände angerechnet?", "Ja. Vorhandene Wert- und Gebrauchsgegenstände verrechnen wir mit dem Auftrag."),
    ]
    service_page("entruempelungen", "Entrümpelung in Bad Saulgau – auch Härtefälle | ReEntOpti",
                 "Entrümpelung von Wohnungen, Häusern und Grundstücken in Bad Saulgau – auch Messie-Wohnungen. Kostenlose Beratung und Angebot, Wertverrechnung, fachgerechte Entsorgung.",
                 "Entrümpelungen", "Wohnungen, Häuser, Grundstücke – und auch die schweren Fälle. Wir räumen fachmännisch, entsorgen fachgerecht und verrechnen, was noch Wert hat. Sie werden wieder aufatmen können.",
                 body, faqs, caption="Sichtung mit Schutzausrüstung", svc_name="Entrümpelung")

    # ---------- Haushaltsauflösungen
    body = f"""
    <section class="light sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <figure class="media tall rv">{img('raum-leer', '(max-width: 900px) 92vw, 45vw')}</figure>
        <div>
          <p class="eyebrow rv">Leistungsumfang</p>
          <h2 class="h-l rv" id="umfang-title" style="--d:.1s">Erst bewerten.<br><span class="accent">Dann räumen.</span></h2>
          <p class="lead rv" style="--d:.15s">Jede Haushaltsauflösung beginnt bei uns mit einer kostenlosen Besichtigung. Dabei schauen wir genau hin – denn was Wert hat, senkt Ihre Kosten.</p>
          <ul class="check-list rv" style="--d:.2s">
            <li>Kostenlose Besichtigung des aufzulösenden Objekts</li>
            <li>Prüfung auf Wertgegenstände, Mobiliar und mobiles Anlagevermögen</li>
            <li>Einschätzung, ob sich eine Versteigerung lohnt – durch einen zugelassenen Auktionator</li>
            <li>Haushaltsauflösung mit Wertverrechnung</li>
            <li>Auf Wunsch kontaktlos mit unserem Schlüssel-Service</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="keyserv sec" aria-labelledby="key-title">
      <svg class="big-key" viewBox="0 0 24 24" aria-hidden="true"><use href="#i-key"/></svg>
      <div class="wrap">
        <div class="keyserv-head">
          <div>
            <p class="eyebrow rv">Schlüssel-Service</p>
            <h2 class="h-l rv" style="--d:.1s" id="key-title">Sie müssen nicht<br>vor Ort sein.</h2>
          </div>
          <p class="lead rv" style="--d:.2s">Ideal, wenn Sie weit weg wohnen oder der Abschied schwerfällt.</p>
        </div>
        <ol class="steps" id="steps">
          <li class="rv"><h3>Schlüssel einwerfen</h3><p>In unseren Briefkasten in der Moosheimer Str. 11, Bad Saulgau.</p></li>
          <li class="rv" style="--d:.1s"><h3>Besichtigung &amp; Angebot</h3><p>Wir besichtigen das Objekt und erstellen ein Angebot.</p></li>
          <li class="rv" style="--d:.2s"><h3>Räumung nach Vorgabe</h3><p>Wir räumen exakt nach Ihren Vorgaben.</p></li>
          <li class="rv" style="--d:.3s"><h3>Abnahme</h3><p>Sie nehmen das geräumte Objekt ab.</p></li>
        </ol>
      </div>
    </section>
"""
    faqs = [
        ("Was passiert bei der Besichtigung?", "Wir prüfen kostenlos, welche Wertgegenstände, welches Mobiliar und welches mobile Anlagevermögen vorhanden sind – und ob sich eine Versteigerung lohnt."),
        ("Muss ich bei der Haushaltsauflösung dabei sein?", "Nicht zwingend. Mit unserem Schlüssel-Service werfen Sie den Schlüssel bei uns in den Briefkasten. Wir besichtigen, erstellen ein Angebot, räumen nach Ihren Vorgaben und Sie nehmen das Objekt zum Schluss ab."),
        ("Werden Möbel und Wertsachen verrechnet?", "Ja. Wir lösen Haushalte mit Wertverrechnung auf – verwertbare Gegenstände werden mit dem Auftrag verrechnet."),
    ]
    service_page("haushaltsaufloesungen", "Haushaltsauflösung in Bad Saulgau mit Wertverrechnung | ReEntOpti",
                 "Haushaltsauflösungen in Bad Saulgau mit kostenloser Besichtigung und Wertverrechnung. Bewertung durch zugelassenen Auktionator, auf Wunsch kontaktlos per Schlüssel-Service.",
                 "Haushalts&shy;auflösungen", "Vom Keller bis zum Dachboden – mit kostenloser Besichtigung, ehrlicher Bewertung und Wertverrechnung. Auf Wunsch, ohne dass Sie vor Ort sein müssen.",
                 body, faqs, caption="Wohnraum vor der Auflösung", svc_name="Haushaltsauflösung")

    # ---------- Nachlassverwertung
    body = f"""
    <section class="light sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="eyebrow rv">Mit Pietät</p>
          <h2 class="h-l rv" id="umfang-title" style="--d:.1s">Erinnerungen<br><span class="accent">mit Respekt behandeln.</span></h2>
          <p class="lead rv" style="--d:.15s">Ein Nachlass ist mehr als ein Inventar. Wir gehen behutsam vor, bewerten ehrlich und verrechnen, was Wert hat – mit Diskretion, Pietät, Seriosität und Fairness.</p>
          <ul class="check-list rv" style="--d:.2s">
            <li>Nachlassverwertung mit Wertverrechnung</li>
            <li>Ankauf von Antiquitäten und Sammlungen</li>
            <li>Ehrliche, sachliche Bewertung durch einen zugelassenen Auktionator und Versteigerer</li>
            <li>Auf Wunsch kontaktlos mit unserem Schlüssel-Service</li>
          </ul>
        </div>
        <div>
          <figure class="media tall rv" style="margin:0">{img('sammlung', '(max-width: 900px) 92vw, 45vw')}</figure>
          <ul class="chips rv" aria-label="Beispiele für angekaufte Gegenstände aus Nachlässen">
            <li class="tag">Münzen</li><li class="tag">Orden</li><li class="tag">Uniformen</li><li class="tag">Blechspielzeug</li><li class="tag">Puppen</li><li class="tag">Möbel</li><li class="tag">Sakrale Gegenstände</li>
          </ul>
        </div>
      </div>
    </section>
"""
    faqs = [
        ("Kaufen Sie Gegenstände aus dem Nachlass an?", "Ja. Wir kaufen Antiquitäten und Sammlungen an – zum Beispiel Münzen, Orden, Uniformen, Blechspielzeug, Puppen, Möbel und sakrale Gegenstände."),
        ("Wer bewertet den Nachlass?", "Wolfgang Jaschinski, Inhaber von ReEntOpti und zugelassener Auktionator und Versteigerer – ehrlich und sachlich."),
        ("Ich wohne nicht in der Nähe – geht das trotzdem?", "Ja. Mit unserem Schlüssel-Service werfen Sie den Schlüssel in unseren Briefkasten; wir besichtigen, erstellen ein Angebot und räumen nach Ihren Vorgaben."),
    ]
    service_page("nachlassverwertungen", "Nachlassverwertung in Bad Saulgau | ReEntOpti",
                 "Nachlassverwertung in Bad Saulgau mit Wertverrechnung: Ankauf von Antiquitäten und Sammlungen, Bewertung durch zugelassenen Auktionator. Diskret, pietätvoll, fair.",
                 "Nachlass&shy;verwertung", "Mit Pietät, Diskretion und Wertverrechnung. Wir bewerten ehrlich, kaufen Antiquitäten und Sammlungen an und kümmern uns um den Rest.",
                 body, faqs, caption="Geräumter Wohnraum", svc_name="Nachlassverwertung")

    # ---------- Betriebsauflösungen
    gal = "".join(f'<figure class="media rv" style="--d:{i * 0.08:.2f}s;margin:0;border-radius:4px;overflow:hidden">{img(n, "(max-width: 900px) 46vw, 30vw")}</figure>'
                  for i, n in enumerate(["halle-leer", "gewerbe-fassade", "autohaus-pylon"]))
    body = f"""
    <section class="light sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="eyebrow rv">Leistungsumfang</p>
          <h2 class="h-l rv" id="umfang-title" style="--d:.1s">Handel. Handwerk.<br><span class="accent">Industrie.</span></h2>
          <ul class="check-list rv" style="--d:.2s">
            <li>Bewertung von Anlagen, Fahrzeugen, Maschinen und Warenlager</li>
            <li>Verwertung bzw. Ankauf von betrieblichem Umlaufvermögen</li>
            <li>Räumung kompletter Unternehmen und Produktionsstätten</li>
            <li>Auch bei Firmeninsolvenzen – in Abstimmung mit Insolvenzverwaltern und Vermietern</li>
            <li>Langjährige Erfahrung</li>
          </ul>
        </div>
        <div>
          {compare('hof-metall', 'hof-tor', '1088 / 1445', 'Gewerbehof', 'Gewerbehof', 'Metall verwertet', '(max-width: 900px) 92vw, 40vw')}
        </div>
      </div>
    </section>

    <section class="dark sec" aria-labelledby="ref-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow rv">Referenzen</p>
          <h2 class="h-l rv" id="ref-title" style="--d:.1s">Aus der Praxis.</h2>
          <p class="lead rv" style="--d:.2s">Zwei Beispiele für Betriebsauflösungen im Rahmen von Firmeninsolvenzen.</p>
        </div>
        <div class="refs" style="grid-template-columns:repeat(auto-fit,minmax(18rem,1fr));margin-top:0">
          <article class="ref rv">
            <span class="kind">Betriebsauflösung · Insolvenz</span>
            <h3>Schlossereibetrieb nahe Schwäbisch Gmünd</h3>
            <p>Ankauf des Betriebs mit gesamtem Maschinen- und Fuhrpark.</p>
            <p class="res">{icon('check')}Übergabe der Immobilie an den Insolvenzverwalter</p>
          </article>
          <article class="ref rv" style="--d:.1s">
            <span class="kind">Betriebsauflösung · Insolvenz</span>
            <h3>Mehrmarken-Autohaus in Singen</h3>
            <p>Im Rahmen einer Firmeninsolvenz: Ankauf der gesamten Werkstattausstattung.</p>
            <p class="res">{icon('check')}Übergabe der Immobilie an den Vermieter</p>
          </article>
        </div>
        <div class="cards" style="margin-top:clamp(1rem,2vw,1.6rem)">{gal}</div>
      </div>
    </section>
"""
    steps = [
        ("Erstgespräch", "Sie schildern uns Betrieb, Umfang und Zeitrahmen – vertraulich."),
        ("Bewertung", "Wir bewerten Anlagen, Fahrzeuge, Maschinen und Warenlager vor Ort."),
        ("Ankauf &amp; Verwertung", "Wir kaufen an oder verwerten das betriebliche Umlaufvermögen."),
        ("Räumung &amp; Übergabe", "Wir räumen und übergeben die Immobilie – etwa an Vermieter oder Insolvenzverwalter."),
    ]
    faqs = [
        ("Übernehmen Sie Betriebsauflösungen bei Insolvenz?", "Ja. Wir arbeiten auch bei Firmeninsolvenzen – in Abstimmung mit Insolvenzverwaltern und Vermietern – und übergeben die Immobilie anschließend geräumt."),
        ("Was bewerten Sie?", "Anlagen, Fahrzeuge, Maschinen und Warenlager. Betriebliches Umlaufvermögen verwerten wir oder kaufen es an."),
        ("Für welche Branchen?", "Für Betriebe aus Handel, Handwerk und Industrie – bis hin zur Räumung kompletter Unternehmen und Produktionsstätten."),
    ]
    service_page("betriebsaufloesungen", "Betriebsauflösung &amp; Firmenräumung – auch bei Insolvenz | ReEntOpti",
                 "Betriebsauflösungen in Handel, Handwerk und Industrie: Bewertung, Ankauf und Verwertung von Maschinen, Fahrzeugen und Warenlager, Räumung kompletter Unternehmen – auch bei Insolvenz.",
                 "Betriebs&shy;auflösungen", "Wir bewerten, verwerten und räumen – vom Warenlager bis zur kompletten Produktionsstätte. Auch bei Firmeninsolvenzen, in Abstimmung mit Insolvenzverwaltern und Vermietern.",
                 body, faqs, steps=steps, caption="Werkstattausstattung", svc_name="Betriebsauflösung")

    # ---------- Antiquitäten-Ankauf
    chips = ["Altgold &amp; Zahngold", "Gold- &amp; Silbermünzen", "Blechspielzeug", "Puppen", "Möbel", "Bilder &amp; Ölgemälde",
             "Porzellan", "Orden &amp; Uniformen", "Säbel, Dolche, Helme, Pickelhauben", "Postkarten", "Sakrale Gegenstände", "Komplette Sammlungen"]
    body = f"""
    <section class="light sec ankauf" aria-labelledby="ankauf-title">
      <div class="wrap ankauf-grid">
        <div class="ankauf-media rv">
          <div class="frame">{img('sammlung', '(max-width: 900px) 92vw, 45vw', attrs=' data-parallax="0.12"')}</div>
          <div class="seal" aria-hidden="true">
            <svg viewBox="0 0 100 100"><defs><path id="circ" d="M50 50m-38 0a38 38 0 1 1 76 0a38 38 0 1 1-76 0"/></defs><text><textPath href="#circ">Ehrlich · Sachlich · Barzahlung · Ehrlich · Sachlich · Barzahlung ·</textPath></text></svg>
            <span>Auktionator<small>zugelassen</small></span>
          </div>
        </div>
        <div>
          <p class="eyebrow rv">Was wir ankaufen</p>
          <h2 class="h-l rv" id="ankauf-title" style="--d:.1s">Wertvolles erkennen.<br><span class="accent">Fair bezahlen.</span></h2>
          <p class="lead rv" style="--d:.2s">Eine kleine Auswahl – bieten Sie uns gern alles an. Der Verkauf von Wertgegenständen ist Vertrauenssache und setzt Kompetenz und Fairness voraus.</p>
          <ul class="chips rv" style="--d:.25s" aria-label="Beispiele für angekaufte Gegenstände">
            {''.join(f'<li class="tag">{c}</li>' for c in chips)}
          </ul>
          <ul class="promise rv" style="--d:.3s">
            <li><strong>Barzahlung</strong>Zu einem moderaten Ankaufspreis</li>
            <li><strong>Ehrliche Bewertung</strong>Sachlich und nachvollziehbar</li>
            <li><strong>Hausbesuch</strong>Auf Wunsch kommen wir zu Ihnen</li>
          </ul>
        </div>
      </div>
    </section>
"""
    steps = [
        ("Termin vereinbaren", "Kostenlos und unverbindlich – telefonisch oder per Anfrage."),
        ("Im Geschäft oder bei Ihnen", "Sie kommen zu uns nach Bad Saulgau – oder wir kommen auf Wunsch zu Ihnen nach Hause."),
        ("Ehrliche Bewertung", "Wolfgang Jaschinski, zugelassener Auktionator und Versteigerer, bewertet sachlich."),
        ("Barzahlung", "Ein moderater Ankaufspreis, damit beide Seiten zufrieden sind – in bar."),
    ]
    faqs = [
        ("Was kaufen Sie an?", "Zum Beispiel Altgold und Zahngold, Gold- und Silbermünzen, Blechspielzeug, Möbel, Bilder und Ölgemälde, Porzellan, Orden, Uniformen, Säbel, Dolche, Helme, Pickelhauben, Postkarten und komplette Sammlungen. Bieten Sie uns gern alles an."),
        ("Wie wird bezahlt?", "In bar – nach einer ehrlichen, sachlichen Bewertung zu einem moderaten Ankaufspreis."),
        ("Kommen Sie auch zu mir nach Hause?", "Ja, auf Wunsch. Alternativ besuchen Sie uns im Geschäft in der Moosheimer Str. 11 in Bad Saulgau. Der Termin ist kostenlos und unverbindlich."),
    ]
    service_page("antiquitaeten-ankauf", "Antiquitäten-Ankauf in Bad Saulgau – Barzahlung | ReEntOpti",
                 "Ankauf von Antiquitäten, Sammlungen, Münzen, Altgold, Blechspielzeug, Orden und mehr in Bad Saulgau. Ehrliche Bewertung durch zugelassenen Auktionator, Barzahlung, Hausbesuch.",
                 "Antiquitäten-Ankauf", "Ehrliche, sachliche Bewertung durch einen zugelassenen Auktionator und Versteigerer – und Barzahlung. Im Geschäft oder auf Wunsch bei Ihnen zu Hause.",
                 body, faqs, steps=steps, caption="Sammlerstücke", svc_name="Antiquitäten-Ankauf", eyebrow="Ankauf")

    # ---------- Recycling & Entsorgung
    body = f"""
    <section class="light sec" aria-labelledby="umfang-title">
      <div class="wrap split">
        <div>
          <p class="eyebrow rv">Kreislauf statt Container</p>
          <h2 class="h-l rv" id="umfang-title" style="--d:.1s">Erst verwerten.<br><span class="accent">Dann entsorgen.</span></h2>
          <p class="lead rv" style="--d:.15s">Was noch gut ist, bekommt ein zweites Leben – im Ankauf, in der Versteigerung, in unserem Schnäppchenkaufhaus oder online. Erst der Rest wird entsorgt.</p>
          <ul class="check-list rv" style="--d:.2s">
            <li>Recycling und Entsorgung aller Art</li>
            <li>Sach- und fachgerecht, unter Beachtung aller gesetzlichen Bestimmungen</li>
            <li>Verwertbares wird verwertet und mit Ihrem Auftrag verrechnet</li>
          </ul>
          <a class="btn btn-ghost rv" style="--fg:var(--ink);box-shadow:inset 0 0 0 1.5px var(--line-l)" href="schnaeppchenkaufhaus.html">Zum Schnäppchenkaufhaus {ARR}</a>
        </div>
        <div>
          {compare('hof-metall', 'hof-tor', '1088 / 1445', 'Gewerbehof', 'Gewerbehof', 'Metall verwertet', '(max-width: 900px) 92vw, 40vw')}
        </div>
      </div>
    </section>
"""
    faqs = [
        ("Was entsorgen Sie?", "Recycling und Entsorgung aller Art – sach- und fachgerecht und unter Beachtung aller gesetzlichen Bestimmungen."),
        ("Wird alles entsorgt?", "Nein. Was noch Wert hat, wird verwertet – etwa durch Ankauf, Versteigerung oder Verkauf – und mit Ihrem Auftrag verrechnet."),
    ]
    service_page("recycling-entsorgung", "Recycling &amp; Entsorgung in Bad Saulgau | ReEntOpti",
                 "Recycling und Entsorgung aller Art in Bad Saulgau – sach- und fachgerecht. Verwertbares wird verwertet und mit dem Auftrag verrechnet.",
                 "Recycling &amp; Entsorgung", "Entsorgung aller Art – sach- und fachgerecht. Und weil wir zuerst verwerten, landet bei uns deutlich weniger im Container.",
                 body, faqs, caption="Metall zur Verwertung", svc_name="Recycling und Entsorgung")

    # ---------- Schnäppchenkaufhaus
    body = f"""
    <section class="dark sec store" aria-labelledby="store-title">
      <div class="wrap store-grid">
        <div>
          <p class="eyebrow rv">Vor Ort stöbern</p>
          <h2 class="sr-only" id="store-title">Mehr als 1.250 m² Verkaufsfläche</h2>
          <p class="store-pre rv" aria-hidden="true">Mehr als</p>
          <p class="store-num rv" aria-hidden="true"><span data-count="1250">1.250</span><sup>m²</sup></p>
          <p class="store-label rv">Verkaufsfläche zum Stöbern – in der Moosheimer Str. 11 in Bad Saulgau. Zu moderaten Preisen.</p>
          <div class="assort rv">
            <div><h3>Industrie &amp; Handwerk</h3><p>Maschinen, Materialien, Werkzeuge und Gerätschaften in Industrie- und Handwerksqualität.</p></div>
            <div><h3>Antikes &amp; Trödel</h3><p>Antikes und hochwertiger Trödel aus Nachlassverwertungen und Haushaltsauflösungen.</p></div>
          </div>
          <div class="store-addr rv">
            {icon('pin')}
            <p>ReEntOpti · Moosheimer Str. 11 · 88348 Bad Saulgau<br><a href="{MAPS}" target="_blank" rel="noopener">Route planen ↗</a> · Besuch vorab gern telefonisch abstimmen: <a href="tel:{TEL}">{TEL_D}</a></p>
          </div>
        </div>
        <div class="store-media rv" style="--d:.15s">
          {img('werkstatt-hubwagen', '(max-width: 900px) 92vw, 45vw', attrs=' data-parallax="0.14"')}
        </div>
      </div>
    </section>

    <section class="light sec" id="kleinanzeigen" aria-labelledby="ka-title">
      <div class="wrap split center">
        <div>
          <p class="eyebrow rv">Online stöbern</p>
          <h2 class="h-l rv" id="ka-title" style="--d:.1s">Unser Shop auf<br><span class="accent">Kleinanzeigen.</span></h2>
          <p class="lead rv" style="--d:.15s">Nicht jedes Stück passt in die Halle – und nicht jeder Käufer wohnt um die Ecke. Deshalb bieten wir einen Teil unserer Ware auch online an: bequem von zu Hause aus stöbern und direkt Kontakt aufnehmen.</p>
          <ul class="check-list rv" style="--d:.2s">
            <li>Maschinen und Anlagen aus Industrie und Handwerk</li>
            <li>Ersatzteile, Werkzeuge und Betriebsausstattung</li>
            <li>Das Angebot wechselt laufend – reinschauen lohnt sich</li>
          </ul>
        </div>
        {ka_panel()}
      </div>
    </section>
"""
    faqs = [
        ("Was gibt es im Schnäppchenkaufhaus?", "Maschinen, Materialien, Werkzeuge und Gerätschaften in Industrie- und Handwerksqualität sowie Antikes und hochwertigen Trödel aus Nachlassverwertungen und Haushaltsauflösungen – zu moderaten Preisen."),
        ("Wo ist das Schnäppchenkaufhaus?", "In der Moosheimer Str. 11 in 88348 Bad Saulgau, mit mehr als 1.250 m² Verkaufsfläche. Stimmen Sie Ihren Besuch am besten vorab telefonisch ab: 07581 537 10 70."),
        ("Kann ich auch online kaufen?", "Ja. Einen Teil unseres Angebots finden Sie in unserem Shop auf Kleinanzeigen unter kleinanzeigen.de/pro/reentopti."),
    ]
    service_page("schnaeppchenkaufhaus", "Schnäppchenkaufhaus Bad Saulgau – 1.250 m² &amp; Kleinanzeigen-Shop | ReEntOpti",
                 "Schnäppchenkaufhaus von ReEntOpti in Bad Saulgau: mehr als 1.250 m² Maschinen, Werkzeuge, Antikes und Trödel zu moderaten Preisen – und online im Kleinanzeigen-Shop.",
                 "Schnäppchen&shy;kaufhaus", "Mehr als 1.250 m² Verkaufsfläche in Bad Saulgau – und online in unserem Kleinanzeigen-Shop. Maschinen, Werkzeuge, Antikes und hochwertiger Trödel zu moderaten Preisen.",
                 body, faqs, steps=None, caption="Antikes &amp; Sammlerstücke", svc_name="Schnäppchenkaufhaus", eyebrow="Kaufen",
                 hero_img="sammlung",
                 actions=(f'<a class="btn" href="{KA}" target="_blank" rel="noopener">Zum Kleinanzeigen-Shop {icon("ext")}</a>'
                          f'<a class="btn btn-ghost" href="{MAPS}" target="_blank" rel="noopener">{icon("pin")}Route planen</a>'))


# ================================================================ PROJEKTE
def build_projekte():
    items = [
        ("autowerkstatt", "gewerbe", "Werkstattausstattung", "Gewerbe"),
        ("bibliothek", "wohnen", "Wohnraum vor der Auflösung", "Wohnen"),
        ("halle-leer", "gewerbe", "Geräumte Halle", "Gewerbe"),
        ("inspektion", "wohnen", "Sichtung mit Schutzausrüstung", "Wohnen"),
        ("gewerbe-fassade", "gewerbe", "Gewerbeobjekt", "Gewerbe"),
        ("garten-winter", "aussen", "Verwildertes Grundstück", "Außen"),
        ("raum-leer", "wohnen", "Leer geräumtes Zimmer", "Wohnen"),
        ("werkstatt-hubwagen", "gewerbe", "Maschinen &amp; Gerätschaften", "Gewerbe"),
        ("retro-raum", "wohnen", "Geräumter Wohnraum", "Wohnen"),
        ("garten-herbst", "aussen", "Grundstück &amp; Außenbereich", "Außen"),
        ("autohaus-pylon", "gewerbe", "Einsatz auf dem Gewerbehof", "Gewerbe"),
    ]
    lis = "".join(
        f'<li class="g-item" data-cat="{c}"><button type="button" data-full="assets/img/{n}-lg.webp">'
        f'<img src="assets/img/{n}-md.webp" width="{IMG[n][0]}" height="{IMG[n][1]}" loading="lazy" decoding="async" alt="{ALT[n]}">'
        f'<span class="cap">{cap} <small>{k}</small></span></button></li>' for n, c, cap, k in items)
    trail = [("./", "Start"), ("projekte.html", "Projekte")]
    html = head("Projekte &amp; Vorher-Nachher | ReEntOpti Bad Saulgau",
                "Echte Vorher-Nachher-Aufnahmen und Referenzen von ReEntOpti: Entrümpelungen, Haushaltsauflösungen und Betriebsauflösungen – vom Wohnraum bis zur Werkhalle.",
                "projekte.html", [dict(BUSINESS), crumbs_ld(trail)])
    html += header("projekte.html")
    html += "  <main id=\"main\">\n"
    html += page_hero(trail, "Projekte", "Einblicke in unsere Arbeit.",
                      "Wohnräume, Werkstätten, Hallen und Außenflächen – unverfälschte Aufnahmen aus dem Arbeitsalltag. Keine Stockfotos.")
    html += f"""
    <section class="dark sec" style="padding-top:0" id="vorher-nachher" aria-labelledby="ba-title">
      <div class="wrap">
        <h2 class="sr-only" id="ba-title">Vorher / Nachher</h2>
        <div class="compare-grid">
          {compare('abstellkammer', 'betonraum', '4 / 3', 'Abstellkammer', 'Abstellkammer', 'Komplett geräumt', '(max-width: 860px) 92vw, 60vw')}
          {compare('hof-metall', 'hof-tor', '1088 / 1445', 'Gewerbehof', 'Gewerbehof', 'Metall verwertet', '(max-width: 860px) 92vw, 36vw', d=.15)}
        </div>
        <p class="compare-hint rv">{icon('drag')}Regler ziehen oder Pfeiltasten nutzen</p>
      </div>
    </section>

    <section class="dark sec" style="padding-top:0" id="galerie" aria-labelledby="gal-title">
      <div class="wrap">
        <h2 class="h-m rv" id="gal-title" style="margin-bottom:1.6rem">Galerie</h2>
        <div class="filters rv" role="group" aria-label="Galerie filtern">
          <button type="button" aria-pressed="true" data-filter="alle">Alle</button>
          <button type="button" aria-pressed="false" data-filter="wohnen">Wohnräume</button>
          <button type="button" aria-pressed="false" data-filter="gewerbe">Gewerbe &amp; Industrie</button>
          <button type="button" aria-pressed="false" data-filter="aussen">Außenbereiche</button>
        </div>
        <ul class="gallery" id="gallery">{lis}</ul>

        <div class="refs" id="referenzen">
          <article class="ref rv">
            <span class="kind">Betriebsauflösung · Insolvenz</span>
            <h3>Schlossereibetrieb nahe Schwäbisch Gmünd</h3>
            <p>Ankauf des Betriebs mit gesamtem Maschinen- und Fuhrpark.</p>
            <p class="res">{icon('check')}Übergabe der Immobilie an den Insolvenzverwalter</p>
          </article>
          <article class="ref rv" style="--d:.1s">
            <span class="kind">Betriebsauflösung · Insolvenz</span>
            <h3>Mehrmarken-Autohaus in Singen</h3>
            <p>Im Rahmen einer Firmeninsolvenz: Ankauf der gesamten Werkstattausstattung.</p>
            <p class="res">{icon('check')}Übergabe der Immobilie an den Vermieter</p>
          </article>
          <article class="ref rv" style="--d:.2s">
            <span class="kind">Entrümpelung · Härtefall</span>
            <h3>Wohnung unter erschwerten Bedingungen</h3>
            <p>Entrümpelung einer Wohnung unter schwierigen Voraussetzungen.</p>
            <p class="res">{icon('check')}Immobilie anschließend über die Sparkasse zu einem guten Preis verkauft</p>
          </article>
        </div>
      </div>
    </section>
"""
    html += cta_band()
    html += "  </main>\n" + footer() + end(lightbox=True)
    write("projekte.html", html)


# ================================================================ ÜBER UNS
def build_ueber_uns():
    trail = [("./", "Start"), ("ueber-uns.html", "Über uns")]
    graph = [dict(BUSINESS), crumbs_ld(trail),
             {"@type": "AboutPage", "url": SITE + "ueber-uns.html", "about": {"@id": SITE + "#business"}}]
    html = head("Über uns – ReEntOpti Bad Saulgau | Diskret, pietätvoll, fair",
                "ReEntOpti aus Bad Saulgau: Recycling, Entsorgung und Optimierung. Inhaber Wolfgang Jaschinski, zugelassener Auktionator und Versteigerer. Diskretion, Pietät, Seriosität und Fairness.",
                "ueber-uns.html", graph)
    html += header("ueber-uns.html")
    html += "  <main id=\"main\">\n"
    html += page_hero(trail, "Über uns", "Hinter jedem Auftrag steht ein Mensch.",
                      "Eine Haushaltsauflösung oder ein Nachlass ist selten nur ein logistisches Thema. Deshalb arbeiten wir mit Ruhe, Respekt und einem klaren Blick für Werte.",
                      image="team", caption="Persönlich vor Ort")
    html += f"""
    <section class="dark principle" id="prinzip" aria-labelledby="prinzip-title">
      <div class="wrap">
        <div class="sec-head">
          <p class="eyebrow rv">Der Name ist Programm</p>
          <h2 class="h-l rv" id="prinzip-title" style="--d:.1s">Drei Silben. <span class="accent">Ein Kreislauf.</span></h2>
          <p class="lead rv" style="--d:.2s">ReEntOpti steht für Recycling, Entsorgung und Optimierung – und für einen Ansatz, bei dem möglichst wenig verloren geht.</p>
        </div>
        <div class="syll">
          <article class="rv"><h3 class="word" aria-label="Recycling"><b>Re</b><span aria-hidden="true">cycling</span></h3><p>Was noch gut ist, bekommt ein zweites Leben – durch Ankauf, Versteigerung, in unserem Schnäppchenkaufhaus oder online.</p></article>
          <article class="rv" style="--d:.12s"><h3 class="word" aria-label="Entsorgung"><b>Ent</b><span aria-hidden="true">sorgung</span></h3><p>Was nicht mehr gebraucht wird, entsorgen wir sach- und fachgerecht – unter Beachtung aller gesetzlichen Bestimmungen.</p></article>
          <article class="rv" style="--d:.24s"><h3 class="word" aria-label="Optimierung"><b>Opti</b><span aria-hidden="true">mierung</span></h3><p>Vorhandene Wert- und Gebrauchsgegenstände verrechnen wir mit Ihrem Auftrag. So arbeitet der Wert Ihrer Dinge für Sie.</p></article>
        </div>
      </div>
    </section>

    <section class="light sec" aria-labelledby="werte-title">
      <div class="wrap split">
        <div>
          <p class="eyebrow rv">Unsere Werte</p>
          <h2 class="h-l rv" id="werte-title" style="--d:.1s">Vertrauen Sie<br><span class="accent">dem Fachmann.</span></h2>
          <p class="lead rv" style="--d:.15s">Seit vielen Jahren genießen wir das volle Vertrauen unserer Auftraggeber – weil wir mit Diskretion, Pietät, Seriosität und Fairness arbeiten.</p>
          <div class="owner rv" style="--d:.2s;margin-top:2rem">
            <span class="badge" aria-hidden="true">{icon('gavel')}</span>
            <p><strong>Wolfgang Jaschinski</strong>Inhaber · zugelassener Auktionator und Versteigerer</p>
          </div>
        </div>
        <ul class="values" style="margin:0">
          <li class="rv"><h3>Diskretion</h3><p>Was wir sehen, bleibt unter uns. Ihre Privatsphäre ist für uns selbstverständlich.</p></li>
          <li class="rv"><h3>Pietät</h3><p>Wir gehen respektvoll mit den Dingen um, an denen Erinnerungen hängen.</p></li>
          <li class="rv"><h3>Seriosität</h3><p>Kostenlose Besichtigung, klares Angebot, Räumung nach gesetzlichen Bestimmungen.</p></li>
          <li class="rv"><h3>Fairness</h3><p>Ehrliche Bewertung und Wertverrechnung – damit beide Seiten zufrieden sind.</p></li>
        </ul>
      </div>
    </section>

    <section class="light sec" style="padding-top:0" aria-labelledby="standort-title">
      <div class="wrap duo">
        <a class="panel img tilt rv" href="schnaeppchenkaufhaus.html" style="text-decoration:none">
          {img('werkstatt-hubwagen', '(max-width: 900px) 92vw, 52vw', alt='')}
          <span class="big">1.250<sup> m²</sup></span>
          <h2 id="standort-title" style="font-size:clamp(1.8rem,3vw,2.6rem)">Moosheimer Str. 11, Bad Saulgau</h2>
          <p>Hier finden Sie uns – und unser Schnäppchenkaufhaus mit mehr als 1.250 m² Verkaufsfläche.</p>
          <span class="btn btn-white">Zum Kaufhaus {ARR}</span>
        </a>
        {ka_panel()}
      </div>
    </section>
"""
    html += cta_band()
    html += "  </main>\n" + footer() + end()
    write("ueber-uns.html", html)


# ================================================================ KONTAKT
FAQ_ALL = [
    ("Was kostet eine Besichtigung?", "Nichts. Beratung, Besichtigung und Angebot sind bei uns kostenlos und unverbindlich."),
    ("Werden Wertgegenstände angerechnet?", "Ja. Vorhandene Wert- und Gebrauchsgegenstände verrechnen wir mit Ihrem Auftrag. Bei der Besichtigung prüfen wir, welche Wertgegenstände, welches Mobiliar und welches mobile Anlagevermögen vorhanden sind – und ob sich eine Versteigerung lohnt."),
    ("Muss ich bei der Räumung anwesend sein?", "Nicht zwingend. Mit unserem Schlüssel-Service werfen Sie den Schlüssel bei uns in den Briefkasten. Wir besichtigen das Objekt, erstellen ein Angebot und räumen nach Ihren Vorgaben. Zum Schluss nehmen Sie das Objekt ab."),
    ("Übernehmen Sie auch schwierige Fälle?", "Ja – auch Härtefälle wie Messie-Wohnungen oder Wohnungen nach Mietnomaden. Unter Beachtung aller gesetzlichen Bestimmungen und mit sach- und fachgerechter Entsorgung."),
    ("Kaufen Sie Antiquitäten und Sammlungen an?", "Ja, gegen Barzahlung. Zum Beispiel Altgold, Gold- und Silbermünzen, Blechspielzeug, Möbel, Gemälde, Porzellan, Orden, Postkarten und komplette Sammlungen. Die Bewertung übernimmt Wolfgang Jaschinski, zugelassener Auktionator und Versteigerer – im Geschäft oder auf Wunsch bei Ihnen zu Hause."),
    ("Übernehmen Sie Betriebsauflösungen, auch bei Insolvenz?", "Ja. Wir bewerten und verwerten Anlagen, Fahrzeuge, Maschinen und Warenlager in Handel, Handwerk und Industrie und räumen komplette Unternehmen und Produktionsstätten – auch bei Firmeninsolvenzen, in Abstimmung mit Insolvenzverwaltern und Vermietern."),
    ("Wo kann ich Ihre Verkaufsware sehen?", "In unserem Schnäppchenkaufhaus in der Moosheimer Str. 11 in Bad Saulgau (mehr als 1.250 m²) und online in unserem Kleinanzeigen-Shop."),
]


def build_kontakt():
    topics = [("Entrümpelung", "Entrümpelung"), ("Haushaltsauflösung", "Haushaltsauflösung"), ("Nachlassverwertung", "Nachlass"),
              ("Betriebsauflösung", "Betriebsauflösung"), ("Antiquitäten-Ankauf", "Ankauf"), ("Schlüssel-Service", "Schlüssel-Service"),
              ("Recycling &amp; Entsorgung", "Entsorgung"), ("Schnäppchenkaufhaus", "Kaufhaus"), ("Sonderaufgabe", "Sonstiges")]
    radios = "".join(
        f'<label><input type="radio" name="topic" value="{v}"{" checked" if i == 0 else ""}><span>{l}</span></label>'
        for i, (v, l) in enumerate(topics))
    trail = [("./", "Start"), ("kontakt.html", "Kontakt")]
    graph = [dict(BUSINESS), crumbs_ld(trail), faq_ld(FAQ_ALL),
             {"@type": "ContactPage", "url": SITE + "kontakt.html", "about": {"@id": SITE + "#business"}}]
    html = head("Kontakt – kostenlose Besichtigung anfragen | ReEntOpti Bad Saulgau",
                "Kontakt zu ReEntOpti in Bad Saulgau: Telefon 07581 537 10 70, Mobil 0171 191 60 49, E-Mail reentopti@web.de. Kostenlose Besichtigung und unverbindliches Angebot.",
                "kontakt.html", graph)
    html += header("kontakt.html")
    html += f"""
  <main id="main">
    <section class="contact sec page-hero" style="padding-bottom:clamp(4rem,8vw,7rem)" aria-labelledby="page-title">
      <div class="wrap contact-grid">
        <div>
          <nav class="crumbs" aria-label="Brotkrumen"><ol><li><a href="./">Start</a></li><li><span aria-current="page">Kontakt</span></li></ol></nav>
          <p class="eyebrow" style="margin-top:2rem">Kontakt</p>
          <h1 id="page-title" style="font-size:clamp(2.6rem,5.4vw,5rem)">Reden wir über<br><span class="accent">Ihr Objekt.</span></h1>
          <a class="bigtel" href="tel:{TEL}" aria-label="Jetzt anrufen: {TEL_D}">{TEL_D}</a>
          <p class="lead">Ein kurzes Gespräch genügt meist, um alles Wichtige zu klären. Besichtigung und Angebot sind kostenlos.</p>
          <ul class="c-list">
            <li><span>Mobil</span><a href="tel:{MOB}">{MOB_D}</a></li>
            <li><span>Telefon</span><a href="tel:{TEL}">{TEL_D}</a></li>
            <li><span>Fax</span><div>{FAX_D}</div></li>
            <li><span>E-Mail</span><a href="mailto:{MAIL}">{MAIL}</a></li>
            <li><span>Adresse</span><div>Moosheimer Str. 11<br>88348 Bad Saulgau<br><a href="{MAPS}" target="_blank" rel="noopener">Route planen ↗</a></div></li>
            <li><span>Online</span><a href="{KA}" target="_blank" rel="noopener">Kleinanzeigen-Shop ↗</a></li>
          </ul>
        </div>

        <form class="form" id="anfrage" novalidate>
          <h2 class="h-m" style="font-size:clamp(1.8rem,2.6vw,2.4rem);margin-bottom:.5rem">Anfrage stellen</h2>
          <p>Füllen Sie die Felder aus – Ihr E-Mail-Programm öffnet sich anschließend mit der fertigen Nachricht.</p>
          <fieldset>
            <legend>Worum geht es?</legend>
            <div class="choice">{radios}</div>
          </fieldset>
          <div class="fields">
            <div class="field"><label for="f-name">Name *</label><input id="f-name" name="name" autocomplete="name" required></div>
            <div class="field"><label for="f-phone">Telefon *</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
            <div class="field"><label for="f-mail">E-Mail</label><input id="f-mail" name="email" type="email" autocomplete="email"></div>
            <div class="field"><label for="f-place">Ort des Objekts</label><input id="f-place" name="place" autocomplete="address-level2" placeholder="z. B. Bad Saulgau"></div>
            <div class="field full"><label for="f-msg">Ihre Nachricht</label><textarea id="f-msg" name="message" placeholder="Was soll geräumt oder bewertet werden? Wie groß ist das Objekt? Bis wann?"></textarea></div>
          </div>
          <p class="form-note" style="margin:1.2rem 0">Es werden keine Daten über diese Website übertragen. Ihre Angaben erreichen uns erst, wenn Sie die vorbereitete E-Mail selbst absenden. Details in der <a href="datenschutz.html#kontakt">Datenschutzerklärung</a>.</p>
          <button class="btn" type="submit">Anfrage per E-Mail vorbereiten {ARR}</button>
          <p class="form-note">* Pflichtfeld. Lieber direkt sprechen? <a href="tel:{TEL}">{TEL_D}</a></p>
          <div class="form-status" role="status" aria-live="polite"></div>
        </form>
      </div>
    </section>
"""
    html += faq_section(FAQ_ALL, title="Kurz &amp; klar beantwortet.")
    html += "  </main>\n" + footer() + end()
    write("kontakt.html", html)


# ================================================================ RECHTLICHES
def legal_page(path, title, desc, trail_name, inner, robots="index, follow"):
    trail = [("./", "Start"), (path, trail_name)]
    html = head(title, desc, path, [crumbs_ld(trail)]).replace(
        '<meta name="robots" content="index, follow, max-image-preview:large">', f'<meta name="robots" content="{robots}">')
    html = html.replace("<body>", '<body class="light">')
    html += header(path).replace("<body>", '<body class="light">')
    html += f"""
  <main id="main" class="legal">
    <div class="wrap">
      <nav class="crumbs" aria-label="Brotkrumen"><ol><li><a href="./" style="color:var(--muted-l)">Start</a></li><li><span aria-current="page" style="color:var(--ink)">{trail_name}</span></li></ol></nav>
{inner}
      <p style="margin-top:3rem"><a href="./">← Zurück zur Startseite</a></p>
    </div>
  </main>
""" + footer() + end()
    write(path, html)


def build_impressum():
    inner = f"""      <p class="eyebrow" style="margin-top:2rem">Rechtliches</p>
      <h1>Impressum</h1>

      <div class="card">
        <h2>Angaben gemäß § 5 DDG</h2>
        <address>
          <strong>ReEntOpti</strong><br>
          Inhaber: Wolfgang Jaschinski<br>
          Moosheimer Straße 11<br>
          88348 Bad Saulgau<br>
          Deutschland
        </address>
      </div>

      <div class="card">
        <h2>Kontakt</h2>
        <address>
          Telefon: <a href="tel:{TEL}">07581 / 537 10 70</a><br>
          Telefax: 07581 / 537 10 71<br>
          Mobil: <a href="tel:{MOB}">0171 / 191 60 49</a><br>
          E-Mail: <a href="mailto:{MAIL}">{MAIL}</a>
        </address>
      </div>

      <div class="card">
        <h2>Umsatzsteuer</h2>
        <p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz:<br><strong style="color:var(--ink)">DE 203 910 816</strong></p>
      </div>

      <!-- OFFEN (nicht veröffentlichen, bevor geklärt): Herr Jaschinski ist laut alter Website "zugelassener Auktionator/Versteigerer".
           Versteigerer benötigen eine Erlaubnis nach § 34b GewO. Falls zutreffend, zuständige Aufsichtsbehörde (Erlaubnisbehörde)
           hier ergänzen. Angabe liegt uns nicht vor und wurde deshalb nicht eingetragen. -->

      <p><a href="datenschutz.html">Zur Datenschutzerklärung</a></p>"""
    legal_page("impressum.html", "Impressum | ReEntOpti Bad Saulgau",
               "Impressum von ReEntOpti, Inhaber Wolfgang Jaschinski, Moosheimer Straße 11, 88348 Bad Saulgau.",
               "Impressum", inner)


def build_datenschutz():
    STAND = "10.11.2026"
    inner = f"""      <p class="eyebrow" style="margin-top:2rem">Rechtliches</p>
      <h1>Datenschutz&shy;erklärung</h1>
      <p class="meta">Stand: {STAND}</p>

      <!-- Offene Punkte sind als HTML-Kommentare mit "BESTÄTIGEN" markiert.
           Vor dem Livegang auf reentopti.de im Quelltext nach "BESTÄTIGEN" suchen und jeden Punkt klären. -->

      <nav class="toc" aria-label="Inhalt der Datenschutzerklärung">
        <strong>Inhalt</strong>
        <ol>
          <li><a href="#verantwortlicher">Verantwortlicher</a></li>
          <li><a href="#ueberblick">Überblick</a></li>
          <li><a href="#hosting">Aufruf der Website und Hosting</a></li>
          <li><a href="#cookies">Cookies und lokale Speicherung</a></li>
          <li><a href="#kontakt">Kontaktaufnahme</a></li>
          <li><a href="#externe-links">Externe Links</a></li>
          <li><a href="#vertrag">Aufträge, Ankauf und Verkauf</a></li>
          <li><a href="#speicherdauer">Speicherdauer</a></li>
          <li><a href="#rechte">Ihre Rechte</a></li>
          <li><a href="#aktualitaet">Aktualität</a></li>
        </ol>
      </nav>

      <!-- MODUL DS-01: Verantwortlicher -->
      <section aria-labelledby="verantwortlicher">
        <h2 id="verantwortlicher">1. Wer für die Datenverarbeitung verantwortlich ist</h2>
        <p>Verantwortlich im Sinne der Datenschutz-Grundverordnung (DSGVO) für die Verarbeitung personenbezogener Daten auf dieser Website ist:</p>
        <address>
          ReEntOpti<br>
          Inhaber: Wolfgang Jaschinski<br>
          Moosheimer Straße 11<br>
          88348 Bad Saulgau<br>
          Deutschland<br>
          Telefon: <a href="tel:{TEL}">07581 / 537 10 70</a><br>
          Telefax: 07581 / 537 10 71<br>
          E-Mail: <a href="mailto:{MAIL}">{MAIL}</a>
        </address>
        <p>Personenbezogene Daten sind alle Informationen, die sich auf eine identifizierte oder identifizierbare Person beziehen – etwa Ihr Name, Ihre Anschrift, Ihre E-Mail-Adresse, Ihre Telefonnummer oder Ihre IP-Adresse. Diese Erklärung zeigt, welche Daten wir in welchem Zusammenhang verarbeiten, warum das geschieht und welche Rechte Sie haben.</p>
      </section>

      <!-- MODUL DS-02: Überblick (bei jeder Änderung der Website mitpflegen) -->
      <section aria-labelledby="ueberblick">
        <h2 id="ueberblick">2. Überblick</h2>
        <div class="table-wrap">
          <table>
            <caption>Verarbeitungen im Überblick (Details in den jeweiligen Abschnitten)</caption>
            <thead>
              <tr>
                <th scope="col">Verarbeitung</th>
                <th scope="col">Daten</th>
                <th scope="col">Rechtsgrundlage</th>
                <th scope="col">Empfänger</th>
                <th scope="col">Speicherdauer</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row">Aufruf der Website (Hosting)</th>
                <td>IP-Adresse, Zeitpunkt, aufgerufene Datei, Statuscode, Datenmenge, Referrer, Browser- und Systeminformationen</td>
                <td>Art. 6 Abs. 1 lit. f DSGVO</td>
                <td>GitHub (Hosting)</td>
                <td>bestimmt GitHub; wir speichern keine Logfiles</td>
              </tr>
              <tr>
                <th scope="row">Kontakt per Telefon, Fax oder E-Mail (auch über das Anfrageformular)</th>
                <td>Kontaktdaten, Ort des Objekts, Inhalt Ihrer Anfrage</td>
                <td>Art. 6 Abs. 1 lit. b bzw. lit. f DSGVO</td>
                <td>E-Mail-Anbieter (WEB.DE)</td>
                <td>bis zur Erledigung, ggf. länger (Abschnitt 8)</td>
              </tr>
              <tr>
                <th scope="row">Externe Links (Kleinanzeigen, Google Maps)</th>
                <td>erst nach Ihrem Klick: Daten beim jeweiligen Anbieter</td>
                <td>–</td>
                <td>keine Übermittlung durch uns</td>
                <td>–</td>
              </tr>
              <tr>
                <th scope="row">Aufträge, Ankauf und Verkauf</th>
                <td>Stamm-, Objekt-, Vertrags-, Kommunikations-, Rechnungs- und Zahlungsdaten</td>
                <td>Art. 6 Abs. 1 lit. b, c und f DSGVO</td>
                <td>Bank; Behörden, soweit gesetzlich verpflichtend</td>
                <td>gesetzliche Aufbewahrungsfristen (Abschnitt 8)</td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <!-- MODUL DS-03: Hosting und Server-Logfiles (GitHub Pages)
           BESTÄTIGEN: Wird die Website später über Cloudflare oder einen anderen Anbieter ausgeliefert, diesen Abschnitt anpassen. -->
      <section aria-labelledby="hosting">
        <h2 id="hosting">3. Aufruf der Website und Hosting</h2>

        <h3>Was dabei verarbeitet wird</h3>
        <p>Wenn Sie diese Website aufrufen, überträgt Ihr Browser technisch zwingend bestimmte Daten an den Server, der die Seite ausliefert: Ihre IP-Adresse, Datum und Uhrzeit der Anfrage, die angeforderte Datei, den HTTP-Statuscode, die übertragene Datenmenge, die zuvor besuchte Seite (Referrer) sowie Angaben zu Browser und Betriebssystem. Ohne diese Übertragung kann die Seite nicht angezeigt werden.</p>

        <h3>Hosting-Anbieter</h3>
        <p>Die Website wird über den Dienst GitHub Pages bereitgestellt. Anbieter ist GitHub, Inc., 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, USA. GitHub empfängt die oben genannten Daten bei jedem Aufruf und verarbeitet sie, um die Seite auszuliefern und den Dienst sicher zu betreiben.</p>
        <p>Wir selbst speichern keine Server-Logfiles und haben nach unserem Kenntnisstand keinen Zugriff auf die bei GitHub anfallenden Zugriffsdaten.</p>
        <!-- BESTÄTIGEN 1: GitHub Pages stellt keine Zugriffslogs bereit; Aussage prüfen. -->

        <h3>Zweck und Rechtsgrundlage</h3>
        <p>Zweck ist die technisch sichere und zuverlässige Bereitstellung unserer Website. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; unser berechtigtes Interesse liegt darin, die Website überhaupt erreichbar und vor Missbrauch geschützt anbieten zu können.</p>

        <h3>Verschlüsselung</h3>
        <p>Die Verbindung zwischen Ihrem Browser und der Website ist per TLS verschlüsselt. Sie erkennen das an „https://“ und dem Schloss-Symbol in der Adresszeile.</p>

        <h3>Übermittlung in die USA</h3>
        <p>GitHub verarbeitet Daten auch in den USA. Nach eigenen Angaben nimmt GitHub am EU-U.S. Data Privacy Framework teil und stützt Übermittlungen im Übrigen in der Regel auf die EU-Standardvertragsklauseln. Die Zertifizierung können Sie auf <a href="https://www.dataprivacyframework.gov/" rel="noopener">dataprivacyframework.gov</a> einsehen.</p>

        <h3>Speicherdauer</h3>
        <p>Wie lange GitHub die Zugriffsdaten speichert, bestimmt GitHub selbst; darauf haben wir keinen Einfluss. Weitere Informationen finden Sie in der <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
      </section>

      <!-- MODUL DS-04: Cookies und ähnliche Technologien (§ 25 TDDDG) -->
      <section aria-labelledby="cookies">
        <h2 id="cookies">4. Cookies und lokale Speicherung</h2>
        <p>Diese Website setzt keine Cookies und legt keine Daten im Local Storage oder Session Storage Ihres Browsers ab. Analyse-, Tracking- und Werbedienste kommen nicht zum Einsatz. Schriftarten, Skripte und Bilder laden wir ausschließlich von unserem eigenen Hosting, nicht von externen Anbietern. Karten, Videos oder Inhalte anderer Websites sind nicht eingebunden.</p>
        <!-- BESTÄTIGEN 2: Code-Prüfung (Browser-Entwicklertools: Anwendung > Cookies/Speicher, Netzwerk) bestätigt diese Aussage. -->
        <p>Da somit keine Informationen auf Ihrem Endgerät gespeichert und keine dort gespeicherten Informationen ausgelesen werden, ist nach § 25 TDDDG keine Einwilligung erforderlich. Ein Cookie-Banner setzen wir deshalb nicht ein.</p>
      </section>

      <!-- MODUL DS-05: Kontaktaufnahme -->
      <section aria-labelledby="kontakt">
        <h2 id="kontakt">5. Kontaktaufnahme</h2>

        <h3>5.1 Telefon, Fax und E-Mail</h3>
        <p>Wenn Sie uns anrufen, ein Fax senden oder per E-Mail schreiben, verarbeiten wir Ihre Kontaktdaten (zum Beispiel Name, Telefonnummer, E-Mail-Adresse), gegebenenfalls Angaben zum Objekt (etwa Ort und Umfang einer Räumung) und die Inhalte Ihrer Anfrage, um Ihr Anliegen zu bearbeiten und zu beantworten. Die Telefon- und E-Mail-Links auf dieser Website öffnen lediglich die Telefon-App oder das E-Mail-Programm Ihres Geräts; über die Website selbst werden dabei keine Daten an uns übertragen.</p>

        <h3>5.2 Anfrageformular</h3>
        <p>Das Anfrageformular auf unserer Kontaktseite überträgt keine Daten an einen Server. Es fasst Ihre Eingaben (Anliegen, Name, Telefon, optional E-Mail, Ort des Objekts und Nachricht) lediglich zu einer E-Mail zusammen und öffnet diese in Ihrem eigenen E-Mail-Programm. Die Daten erreichen uns erst, wenn Sie diese E-Mail selbst absenden. Bis dahin verbleiben Ihre Eingaben ausschließlich in Ihrem Browser; gespeichert werden sie dort nicht.</p>

        <h3>5.3 Zweck, Rechtsgrundlage und Empfänger</h3>
        <p>Rechtsgrundlage ist Art. 6 Abs. 1 lit. b DSGVO, wenn Ihre Anfrage auf einen Vertrag zielt (etwa eine Entrümpelung, Haushaltsauflösung oder einen Ankauf) oder einen bestehenden Vertrag betrifft, andernfalls Art. 6 Abs. 1 lit. f DSGVO (unser Interesse, Anfragen sachgerecht zu beantworten).</p>
        <p>Empfänger Ihrer E-Mails ist der Anbieter, bei dem wir unser E-Mail-Postfach führen: WEB.DE, ein Dienst der 1&amp;1 Mail &amp; Media GmbH, Brauerstraße 48, 76135 Karlsruhe, Deutschland. E-Mails werden auf dem Transportweg nicht durchgehend Ende-zu-Ende verschlüsselt; vertrauliche Inhalte sollten Sie deshalb nicht ungeschützt per E-Mail senden.</p>
        <!-- BESTÄTIGEN 3: Anschrift des E-Mail-Anbieters (WEB.DE / 1&1 Mail & Media GmbH) aktuell prüfen. -->
      </section>

      <!-- MODUL DS-06: Externe Links -->
      <section aria-labelledby="externe-links">
        <h2 id="externe-links">6. Externe Links</h2>
        <p>Unsere Website verlinkt auf Angebote anderer Anbieter. Diese Inhalte sind nicht eingebunden: Erst wenn Sie einen solchen Link anklicken, verlassen Sie unsere Website, und der jeweilige Anbieter erhält die beim Aufruf üblichen Daten (insbesondere Ihre IP-Adresse sowie Browser- und Systeminformationen). Für die Verarbeitung dort ist der jeweilige Anbieter verantwortlich.</p>
        <ul>
          <li><strong>Kleinanzeigen-Shop:</strong> Links zu unserem Shop auf kleinanzeigen.de, betrieben von der kleinanzeigen.de GmbH, Dernburgstraße 50, 14057 Berlin. Es gilt die <a href="https://themen.kleinanzeigen.de/datenschutzerklaerung/" rel="noopener">Datenschutzerklärung von Kleinanzeigen</a>.</li>
          <li><strong>Routenplanung:</strong> Links „Route planen“ zu Google Maps, betrieben von der Google Ireland Limited, Gordon House, Barrow Street, Dublin 4, Irland. Es gilt die <a href="https://policies.google.com/privacy?hl=de" rel="noopener">Datenschutzerklärung von Google</a>.</li>
        </ul>
        <p>Wenn Sie uns über unseren Kleinanzeigen-Shop kontaktieren oder dort etwas kaufen, erhalten wir die Daten, die Sie uns über die Plattform mitteilen (zum Beispiel Ihren Nutzernamen, Ihre Nachrichten und – beim Kauf – Ihre Kontakt- und Lieferdaten). Diese verarbeiten wir wie in Abschnitt 5 und 7 beschrieben.</p>
      </section>

      <!-- MODUL DS-07: Aufträge, Ankauf, Verkauf, Vertragsabwicklung -->
      <section aria-labelledby="vertrag">
        <h2 id="vertrag">7. Aufträge, Ankauf und Verkauf</h2>
        <p>Kommt es zu einem Auftrag – etwa einer Entrümpelung, Haushaltsauflösung, Nachlassverwertung oder Betriebsauflösung –, zu einem Ankauf oder zu einem Verkauf, verarbeiten wir die dafür erforderlichen Daten: Name und gegebenenfalls Firma, Anschrift, Kontaktdaten, Angaben zum Objekt (Anschrift, Umfang, Zugangsmöglichkeiten wie etwa die Schlüsselübergabe), Vertragsdaten, Angaben zu angekauften oder verrechneten Gegenständen sowie Rechnungs- und Zahlungsdaten. Zwecke sind die Durchführung des Vertrags, die Kommunikation mit Ihnen, die Rechnungsstellung und die Erfüllung steuer- und handelsrechtlicher Pflichten.</p>
        <p>Beim Ankauf von Wertgegenständen erheben wir außerdem die Angaben, zu deren Erhebung wir gesetzlich verpflichtet sind.</p>
        <!-- BESTÄTIGEN 4: Werden beim Ankauf (z. B. Altgold, Münzen gegen Barzahlung) Ausweisdaten erfasst – etwa wegen Geldwäschegesetz ab den
             gesetzlichen Schwellenwerten oder als Ankaufsbeleg? Falls ja, hier konkret benennen (Daten, Rechtsgrundlage Art. 6 Abs. 1 lit. c DSGVO, Frist). -->
        <!-- BESTÄTIGEN 5: Werden bei Besichtigungen Fotos des Objekts für das Angebot gemacht, oder werden bei Räumungen gefundene
             persönliche Unterlagen nach einem festen Verfahren behandelt (Übergabe an Auftraggeber, Vernichtung)? Falls ja, hier ergänzen. -->
        <p>Rechtsgrundlagen sind Art. 6 Abs. 1 lit. b DSGVO (Vertrag und vorvertragliche Maßnahmen), Art. 6 Abs. 1 lit. c DSGVO (gesetzliche Pflichten, insbesondere Buchführungs- und Aufbewahrungspflichten) und Art. 6 Abs. 1 lit. f DSGVO (Dokumentation der Geschäftsvorgänge sowie Geltendmachung und Abwehr von Rechtsansprüchen).</p>
        <p>Wir geben Daten nur weiter, soweit das zur Vertragsabwicklung erforderlich ist (zum Beispiel an Ihre oder unsere Bank bei einer Zahlung, oder bei Betriebsauflösungen an beteiligte Insolvenzverwalter oder Vermieter, soweit Sie uns damit beauftragen) oder wir gesetzlich dazu verpflichtet sind (zum Beispiel gegenüber Finanzbehörden). Die Bereitstellung der Daten ist für einen Vertragsschluss erforderlich; ohne sie können wir den Auftrag nicht durchführen.</p>
        <!-- BESTÄTIGEN 6: Weitere Empfänger? (z. B. Steuerberater, Entsorgungsbetriebe, Auktionshäuser) – falls ja, ergänzen. -->
        <p>Eine automatisierte Entscheidungsfindung einschließlich Profiling nach Art. 22 DSGVO findet nicht statt.</p>
      </section>

      <!-- MODUL DS-08: Speicherdauer -->
      <section aria-labelledby="speicherdauer">
        <h2 id="speicherdauer">8. Speicherdauer</h2>
        <ul>
          <li><strong>Zugriffsdaten beim Hosting:</strong> Die Dauer bestimmt GitHub (Abschnitt 3).</li>
          <li><strong>Anfragen ohne Vertragsschluss</strong> (Telefon, Fax, E-Mail, Anfrageformular, Kleinanzeigen-Nachrichten): Wir löschen sie, sobald Ihr Anliegen abschließend geklärt ist, sofern keine Aufbewahrungspflicht besteht.</li>
          <li><strong>Vertragsbezogene Daten und Kommunikation:</strong> Nach Vertragsende speichern wir sie so lange, wie gesetzliche Aufbewahrungsfristen bestehen. Das sind nach den steuer- und handelsrechtlichen Vorschriften in der Regel sechs Jahre für Geschäftsbriefe und acht Jahre für Buchungsbelege. Die Fristen laufen ab dem Ende des Kalenderjahres, in dem die jeweilige Unterlage entstanden ist.</li>
          <li><strong>Rechtsansprüche:</strong> Soweit es zur Geltendmachung oder Abwehr von Ansprüchen erforderlich ist, bewahren wir Daten bis zum Ablauf der jeweiligen Verjährungsfrist auf.</li>
        </ul>
        <p>Danach löschen wir die Daten oder schränken ihre Verarbeitung ein, soweit nicht ein anderer gesetzlicher Grund entgegensteht.</p>
      </section>

      <!-- MODUL DS-09: Betroffenenrechte -->
      <section aria-labelledby="rechte">
        <h2 id="rechte">9. Ihre Rechte</h2>
        <p>Ihnen stehen gegenüber uns folgende Rechte zu:</p>
        <ul>
          <li>Auskunft über die zu Ihrer Person verarbeiteten Daten (Art. 15 DSGVO)</li>
          <li>Berichtigung unrichtiger Daten (Art. 16 DSGVO)</li>
          <li>Löschung Ihrer Daten (Art. 17 DSGVO)</li>
          <li>Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
          <li>Herausgabe der von Ihnen bereitgestellten Daten in einem gängigen, maschinenlesbaren Format (Art. 20 DSGVO)</li>
          <li>Widerruf einer erteilten Einwilligung mit Wirkung für die Zukunft (Art. 7 Abs. 3 DSGVO), soweit eine Verarbeitung auf Einwilligung beruht; das ist auf dieser Website derzeit nicht der Fall</li>
        </ul>
        <p>Zur Ausübung genügt eine formlose Nachricht an die in Abschnitt 1 genannten Kontaktdaten. Wir können Nachweise verlangen, wenn Zweifel an Ihrer Identität bestehen.</p>

        <div class="box" role="note" aria-labelledby="widerspruch">
          <h3 id="widerspruch">Ihr Widerspruchsrecht (Art. 21 DSGVO)</h3>
          <p>Sie haben das Recht, aus Gründen, die sich aus Ihrer besonderen Situation ergeben, jederzeit gegen die Verarbeitung Ihrer personenbezogenen Daten Widerspruch einzulegen, soweit diese auf Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse) beruht. Wir verarbeiten die Daten dann nicht mehr, es sei denn, wir können zwingende schutzwürdige Gründe nachweisen, die Ihre Interessen, Rechte und Freiheiten überwiegen, oder die Verarbeitung dient der Geltendmachung, Ausübung oder Verteidigung von Rechtsansprüchen.</p>
          <p>Den Widerspruch richten Sie formlos an die in Abschnitt 1 genannten Kontaktdaten.</p>
        </div>

        <h3>Beschwerderecht bei der Aufsichtsbehörde</h3>
        <p>Sie können sich nach Art. 77 DSGVO bei einer Datenschutzaufsichtsbehörde beschweren, insbesondere in dem Mitgliedstaat Ihres Aufenthaltsorts, Ihres Arbeitsplatzes oder des Orts des mutmaßlichen Verstoßes. Für uns zuständig ist der Landesbeauftragte für den Datenschutz und die Informationsfreiheit Baden-Württemberg, Lautenschlagerstraße 20, 70173 Stuttgart, <a href="https://www.baden-wuerttemberg.datenschutz.de" rel="noopener">www.baden-wuerttemberg.datenschutz.de</a>.</p>
      </section>

      <!-- MODUL DS-10: Änderungen -->
      <section aria-labelledby="aktualitaet">
        <h2 id="aktualitaet">10. Aktualität dieser Erklärung</h2>
        <p>Wir passen diese Erklärung an, wenn sich die Website, eingesetzte Dienste oder die Rechtslage ändern. Maßgeblich ist die jeweils hier veröffentlichte Fassung. Stand: {STAND}.</p>
      </section>

      <p><a href="impressum.html">Zum Impressum</a></p>"""
    legal_page("datenschutz.html", "Datenschutzerklärung | ReEntOpti Bad Saulgau",
               "Informationen zur Verarbeitung personenbezogener Daten auf der Website von ReEntOpti, Bad Saulgau, nach Art. 13 DSGVO.",
               "Datenschutz", inner)


# ================================================================ WEITERLEITUNGEN (alte URLs)
def build_redirects():
    red = {
        "hauhaltsaufloesungen.html": ("haushaltsaufloesungen.html", "Haushaltsauflösungen"),
        "sonderaufgaben.html": ("leistungen.html#sonderaufgaben", "Sonderaufgaben"),
        "sitemap.html": ("./", "Startseite"),
    }
    for f, (target, t) in red.items():
        canon = SITE + ("" if target == "./" else target.split("#")[0])
        write(f, f"""<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <title>{t} | ReEntOpti Bad Saulgau</title>
  <meta name="robots" content="noindex, follow">
  <link rel="canonical" href="{canon}">
  <meta http-equiv="refresh" content="0; url={target}">
  <script>location.replace('{target}');</script>
</head>
<body>
  <p>Diese Seite ist umgezogen: <a href="{target}">{t} bei ReEntOpti</a></p>
</body>
</html>
""")


def build_sitemap():
    pages = ["", "leistungen.html"] + [s["slug"] + ".html" for s in SERVICES] + \
            ["projekte.html", "ueber-uns.html", "kontakt.html", "impressum.html", "datenschutz.html"]
    rows = []
    for p in pages:
        pr = "1.0" if p == "" else ("0.3" if p in ("impressum.html", "datenschutz.html") else "0.8")
        rows.append(f"  <url><loc>{SITE}{p}</loc><lastmod>2026-11-10</lastmod><priority>{pr}</priority></url>")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "\n".join(rows) + "\n</urlset>\n")


if __name__ == "__main__":
    build_index()
    build_leistungen()
    build_services()
    build_projekte()
    build_ueber_uns()
    build_kontakt()
    build_impressum()
    build_datenschutz()
    build_redirects()
    build_sitemap()
