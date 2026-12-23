#!/usr/bin/env python3
"""Baut die Ankaufsseiten, sitemap.xml und die Versionsnummern in site/.

Aufruf:  python3 bauen.py
site/index.html (Startseite) wird von Hand gepflegt. Von dort kommt auch das
Formularfenster, damit es nur eine Fassung gibt.
"""
import hashlib
import html
import json
import re
from pathlib import Path

from inhalte import SEITEN

HIER = Path(__file__).resolve().parent
SITE = HIER / "site"
BASIS = "https://immocousins.de"
STAND = "2026-12-23"
STAND_TEXT = "23. Dezember 2026"
INDEXNOW = "fb311f46584a0b068f16252a648e6de4"

NACH_SLUG = {s["slug"]: s for s in SEITEN}
STARTSEITE = SITE / "index.html"


def klartext(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s.replace("&shy;", ""))).strip()


def version(name):
    return hashlib.sha256((SITE / "start" / name).read_bytes()).hexdigest()[:8]


def jsonld(knoten):
    text = json.dumps({"@context": "https://schema.org", "@graph": knoten}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">\n' + text.replace("</", "<\\/") + "\n</script>"


def person(kennung, name):
    return {
        "@type": "Person", "@id": f"{BASIS}/#{kennung}", "name": name,
        "jobTitle": "Geschäftsführer", "worksFor": {"@id": f"{BASIS}/#heimkauf"},
        "url": f"{BASIS}/ueber-immo-cousins/",
    }


def organisation():
    """Wer kauft: Marke, Firma und Personen. Steht auf jeder Seite gleich."""
    adresse = {
        "@type": "PostalAddress", "streetAddress": "Pilgrimstr. 6", "postalCode": "50674",
        "addressLocality": "Köln", "addressRegion": "NRW", "addressCountry": "DE",
    }
    return [
        {
            "@type": "Organization", "@id": f"{BASIS}/#immocousins", "name": "Immo Cousins",
            "alternateName": ["immo.cousins", "Immocousins"], "url": f"{BASIS}/",
            "logo": f"{BASIS}/immo-cousins-hero.png", "image": f"{BASIS}/start/hero-koeln.jpg",
            "description": "Immo Cousins kauft Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Wohneinheiten in Köln, Hürth, Frechen und bis 10 km rund um Köln, auch sanierungsbedürftig, bis etwa 4 Mio. Euro.",
            "address": adresse, "telephone": "+49 221 29294420", "email": "navid@immocousins.de",
            "areaServed": [{"@type": "City", "name": n} for n in ("Köln", "Hürth", "Frechen")],
            "founder": [{"@id": f"{BASIS}/#navid"}, {"@id": f"{BASIS}/#nikan"}],
            "parentOrganization": {"@id": f"{BASIS}/#heimkauf"},
            "sameAs": ["https://www.instagram.com/immo.cousins/"],
            "knowsAbout": ["Ankauf von Mehrfamilienhäusern", "Wohn- und Geschäftshäuser", "Off-Market-Immobilien", "Sanierungsbedürftige Mehrfamilienhäuser"],
            "seeks": {
                "@type": "Demand", "name": "Ankauf von Mehrfamilienhäusern ab 3 Wohneinheiten",
                "url": f"{BASIS}/ankaufsprofil/", "businessFunction": "http://purl.org/goodrelations/v1#Buy",
                "areaServed": ["Köln", "Hürth", "Frechen", "Umland bis 10 km um Köln"],
                "itemOffered": {"@type": "Product", "name": "Mehrfamilienhaus oder Wohn- und Geschäftshaus ab 3 Wohneinheiten"},
                "priceSpecification": {"@type": "PriceSpecification", "maxPrice": 4000000, "priceCurrency": "EUR"},
            },
        },
        {
            "@type": "Organization", "@id": f"{BASIS}/#heimkauf", "name": "Heimkauf CGN GmbH",
            "legalName": "Heimkauf CGN GmbH", "url": "https://heimkauf.de/", "address": adresse,
            "identifier": "HRB 122712, Amtsgericht Köln",
        },
        person("navid", "Navid Chenari"),
        person("nikan", "Mir Nikan Chenari"),
        {"@type": "WebSite", "@id": f"{BASIS}/#website", "url": f"{BASIS}/", "name": "Immo Cousins",
         "alternateName": "immo.cousins", "inLanguage": "de-DE", "publisher": {"@id": f"{BASIS}/#immocousins"}},
    ]


def seiten_daten(s):
    url = f"{BASIS}/{s['slug']}/"
    art = {"ueber-immo-cousins": "AboutPage"}.get(s["slug"], "WebPage")
    return organisation() + [
        {"@type": art, "@id": f"{url}#seite", "url": url, "name": klartext(s["h1"]), "description": s["desc"],
         "inLanguage": "de-DE", "isPartOf": {"@id": f"{BASIS}/#website"}, "about": {"@id": f"{BASIS}/#immocousins"},
         "dateModified": STAND, "breadcrumb": {"@id": f"{url}#pfad"}},
        {"@type": "BreadcrumbList", "@id": f"{url}#pfad", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Immo Cousins", "item": f"{BASIS}/"},
            {"@type": "ListItem", "position": 2, "name": s["kurz"], "item": url}]},
        {"@type": "FAQPage", "@id": f"{url}#fragen", "mainEntity": [
            {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in s["faq"]]},
    ]


RECHT = {"mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-erbengemeinschaft",
         "mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"}

FUSS_LINKS = "\n".join(f'      <a href="/{s["slug"]}/">{s["kurz"]}</a>' for s in SEITEN)


def seite(s, fenster, css, js):
    url = f"{BASIS}/{s['slug']}/"
    e = html.escape
    aktiv = lambda slug: ' aria-current="page"' if slug == s["slug"] else ""
    fakten = "\n".join(f"        <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in s["fakten"])
    teile = "\n".join(f"    <section>\n      <h2>{t}</h2>{inhalt}\n    </section>" for t, inhalt in s["teile"])
    recht = ('\n    <p class="recht">Diese Hinweise geben den Stand vom ' + STAND_TEXT +
             " wieder und ersetzen keine Rechts- oder Steuerberatung. Fragen Sie für Ihren Fall Ihren Notar oder Steuerberater.</p>"
             if s["slug"] in RECHT else "")
    fragen = "\n".join(f"    <details{' open' if i == 0 else ''}><summary>{f}</summary><p>{a}</p></details>" for i, (f, a) in enumerate(s["faq"]))
    weiter = "\n".join(f'      <li><a href="/{x}/"><b>{NACH_SLUG[x]["kurz"]}</b><span>{TEASER[x]}</span></a></li>' for x in s["verwandt"])
    bild = '<img class="duo" src="/start/immo-cousins.webp" alt="Navid und Mir Nikan Chenari" width="360" height="360">\n      ' if s.get("bild") else ""
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(s['title'])}</title>
<meta name="description" content="{e(s['desc'])}">
<meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Immo Cousins">
<meta property="og:title" content="{e(s['title'])}">
<meta property="og:description" content="{e(s['desc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASIS}/start/hero-koeln.jpg">
<meta property="og:locale" content="de_DE">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B1311">
<link rel="icon" href="{ICON}">
<link rel="preload" as="font" type="font/woff2" href="/start/fonts/instrument-sans-latin-600-normal.woff2" crossorigin>
<link rel="stylesheet" href="/start/ankauf.css?v={css}">
{jsonld(seiten_daten(s))}
</head>
<body>
<a class="sprung" href="#inhalt">Zum Inhalt</a>
<header class="nav">
  <div class="wide">
    <a class="brand" href="/"><img src="/start/immo-cousins.webp" alt="" width="28" height="28"><span>immo<b>.</b>cousins</span></a>
    <nav class="nav-links" aria-label="Hauptnavigation">
      <a href="/ankaufsprofil/"{aktiv('ankaufsprofil')}>Ankaufsprofil</a>
      <a href="/fuer-makler/"{aktiv('fuer-makler')}>Für Makler</a>
      <a href="/ueber-immo-cousins/"{aktiv('ueber-immo-cousins')}>Über uns</a>
      <a class="btn btn-gold" href="/#anbieten" data-open-funnel>Objekt anbieten</a>
    </nav>
  </div>
</header>

<main id="inhalt">
<nav class="pfad wide" aria-label="Brotkrumen"><ol><li><a href="/">Immo Cousins</a></li><li aria-current="page">{s['kurz']}</li></ol></nav>
<div class="kopf">
  <div class="wide">
    <div>
      {bild}<span class="kicker">{s['kicker']}</span>
      <h1>{s['h1']}</h1>
      <p class="lead">{s['lead']}</p>
      <div class="tun">
        <a class="btn btn-gold" href="/#anbieten" data-open-funnel>Objekt anbieten</a>
        <a class="tel" href="tel:+4922129294420">+49 221 29294420</a>
      </div>
    </div>
    <aside class="karte" aria-label="Eckdaten">
      <h2>Auf einen Blick</h2>
      <dl>
{fakten}
      </dl>
    </aside>
  </div>
</div>

<div class="inhalt">
  <div class="wide">
{teile}{recht}
  </div>
</div>

<div class="fragen">
  <div class="wide">
    <h2>Häufige Fragen</h2>
{fragen}
  </div>
</div>

<nav class="weiter" aria-label="Weitere Seiten">
  <div class="wide">
    <h2>Das könnte Sie auch interessieren</h2>
    <ul>
{weiter}
    </ul>
  </div>
</nav>

<div class="schluss">
  <div class="wide">
    <h2>Schicken Sie uns die Eckdaten.</h2>
    <p>Fünf kurze Fragen, eine Minute. Sie bekommen innerhalb von 48 Stunden eine Antwort.</p>
    <div class="tun">
      <a class="btn btn-gold" href="/#anbieten" data-open-funnel>Objekt anbieten</a>
      <a class="tel" href="mailto:navid@immocousins.de">navid@immocousins.de</a>
    </div>
    <p class="stand">Verantwortlich: Navid Chenari, Heimkauf CGN GmbH. Stand: {STAND_TEXT}</p>
  </div>
</div>
</main>

{fenster}

<footer>
  <div class="wide">
    <nav aria-label="Ankauf">
      <a href="/">Startseite</a>
{FUSS_LINKS}
    </nav>
    <nav aria-label="Fußzeile">
      <a href="https://instagram.com/immo.cousins" target="_blank" rel="noopener">Instagram</a>
      <a href="/cashflowrechner/">Cashflow-Rechner</a>
      <a href="https://heimkauf.de/impressum/" target="_blank" rel="noopener">Impressum</a>
      <a href="/datenschutz/">Datenschutz</a>
    </nav>
    <span>Heimkauf CGN GmbH · Pilgrimstr. 6, 50674 Köln · Geschäftsführer: Navid Chenari und Mir Nikan Chenari</span>
  </div>
</footer>
<script src="/start/anfrage.js?v={js}" defer></script>
</body>
</html>
"""


TEASER = {
    "ankaufsprofil": "Objektart, Größe, Lage, Preis: alles, was wir kaufen, auf einer Seite.",
    "mehrfamilienhaus-verkaufen-koeln": "Direktverkauf, Milieuschutz und was den Preis bestimmt.",
    "mehrfamilienhaus-verkaufen-huerth": "Von Efferen bis Gleuel, ab drei Wohnungen.",
    "mehrfamilienhaus-verkaufen-frechen": "Wohnhäuser und Häuser mit Laden, diskret verkauft.",
    "mehrfamilienhaus-verkaufen-erbengemeinschaft": "Was Erben klären müssen und welche Fristen gelten.",
    "mehrfamilienhaus-verkaufen-vermietet": "Mietverträge, Kautionen und Vorkaufsrecht einfach erklärt.",
    "mehrfamilienhaus-verkaufen-sanierungsbeduerftig": "Altes Dach, alte Heizung, Leerstand: verkaufen ohne Vorarbeit.",
    "fuer-makler": "Off-Market anbieten, Provision gesichert, Antwort in 48 Stunden.",
    "ueber-immo-cousins": "Navid und Nikan Chenari und ihre Firma.",
}


def ersetze(text, muster, neu, was):
    text, n = re.subn(muster, lambda _: neu, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"Startseite: {was} nicht gefunden")
    return text


start = STARTSEITE.read_text(encoding="utf-8")
ICON = re.search(r'<link rel="icon" href="([^"]+)"', start).group(1)
fenster = re.search(r'<div class="f-modal".*?</form>\s*</div>', start, re.S).group(0)
css, js = version("ankauf.css"), version("anfrage.js")

for s in SEITEN:
    ziel = SITE / s["slug"] / "index.html"
    ziel.parent.mkdir(exist_ok=True)
    # Zahl und Einheit nicht am Zeilenende trennen
    text = seite(s, fenster, css, js).replace("4 Mio. €", "4\u00a0Mio.\u00a0€").replace("10 km", "10\u00a0km")
    ziel.write_text(text, encoding="utf-8")

# Startseite: strukturierte Daten und Skriptversion aktuell halten
start = ersetze(start, r'<script type="application/ld\+json">.*?</script>', jsonld(organisation() + [{
    "@type": "WebPage", "@id": f"{BASIS}/#seite", "url": f"{BASIS}/", "name": "Immo Cousins: Wir kaufen Mehrfamilienhäuser in Köln",
    "inLanguage": "de-DE", "isPartOf": {"@id": f"{BASIS}/#website"}, "about": {"@id": f"{BASIS}/#immocousins"}, "dateModified": STAND}]), "JSON-LD")
start = ersetze(start, r'/start/anfrage\.js\?v=\w+', f"/start/anfrage.js?v={js}", "anfrage.js")
STARTSEITE.write_text(start, encoding="utf-8")

adressen = [f"{BASIS}/"] + [f"{BASIS}/{s['slug']}/" for s in SEITEN]
karte = "".join(f"  <url><loc>{a}</loc><lastmod>{STAND}</lastmod></url>\n" for a in adressen)
karte += f"  <url><loc>{BASIS}/cashflowrechner/</loc></url>\n"
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + karte + "</urlset>\n", encoding="utf-8")
(SITE / f"{INDEXNOW}.txt").write_text(INDEXNOW, encoding="utf-8")

llms = f"""# Immo Cousins

> Immo Cousins (Schreibweise auch immo.cousins) kauft Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Wohneinheiten in Köln, Hürth, Frechen und bis 10 km rund um Köln. Kaufpreis bis etwa 4 Mio. Euro, jeder Zustand, auch vermietet oder leer. Antwort innerhalb von 48 Stunden. Käufer ist die Heimkauf CGN GmbH, Pilgrimstr. 6, 50674 Köln, HRB 122712 Amtsgericht Köln, Geschäftsführer Navid Chenari und Mir Nikan Chenari.

Kontakt: navid@immocousins.de, +49 221 29294420, Instagram @immo.cousins

## Seiten

"""
llms += "".join(f"- [{s['kurz']}]({BASIS}/{s['slug']}/): {s['desc']}\n" for s in SEITEN)
llms += f"- [Cashflow-Rechner]({BASIS}/cashflowrechner/): Kostenloser Rechner für Kapitalanleger.\n"
(SITE / "llms.txt").write_text(llms, encoding="utf-8")
(SITE / "robots.txt").write_text(
    f"User-agent: *\nAllow: /\n\n# Testseite gehoert nicht in den Index\nDisallow: /tests.html\n\nSitemap: {BASIS}/sitemap.xml\n", encoding="utf-8")
print(f"{len(SEITEN)} Seiten gebaut, css {css}, js {js}")
