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

from inhalte import SEITEN as ANKAUF
from orte import EIGENE, ORTSSEITEN
from ratgeber import RATGEBER
from wissen import ENTITAETEN, KI_INFO, THEMEN

HIER = Path(__file__).resolve().parent
SITE = HIER / "site"
BASIS = "https://immocousins.de"
STAND = "2026-12-24"
STAND_TEXT = "24. Dezember 2026"
INDEXNOW = "fb311f46584a0b068f16252a648e6de4"

SEITEN = ANKAUF + ORTSSEITEN + RATGEBER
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
            "areaServed": [{"@type": "City", "name": n} for n in ("Köln", *EIGENE)],
            "founder": [{"@id": f"{BASIS}/#navid"}, {"@id": f"{BASIS}/#nikan"}],
            "parentOrganization": {"@id": f"{BASIS}/#heimkauf"},
            "sameAs": ["https://www.instagram.com/immo.cousins/"],
            "knowsAbout": ["Ankauf von Mehrfamilienhäusern", "Wohn- und Geschäftshäuser", "Off-Market-Immobilien", "Sanierungsbedürftige Mehrfamilienhäuser"],
            "seeks": {
                "@type": "Demand", "name": "Ankauf von Mehrfamilienhäusern ab 3 Wohneinheiten",
                "url": f"{BASIS}/ankaufsprofil/", "businessFunction": "http://purl.org/goodrelations/v1#Buy",
                "areaServed": ["Köln", *EIGENE, "Umland bis 10 km um Köln"],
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
    ] + ([{"@type": "FAQPage", "@id": f"{url}#fragen", "mainEntity": [
        {"@type": "Question", "name": f, "acceptedAnswer": {"@type": "Answer", "text": a}} for f, a in s["faq"]]}] if s.get("faq") else [])


RECHT = {"mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-verkaufen-erbengemeinschaft",
         "mehrfamilienhaus-verkaufen-vermietet", "mehrfamilienhaus-verkaufen-sanierungsbeduerftig"}

# In der Fußzeile stehen nur die Ankaufsseiten und die beiden Ortsübersichten, alles Weitere führt die Seitenübersicht.
FUSS_LINKS = "\n".join(f'      <a href="/{s["slug"]}/">{s["kurz"]}</a>' for s in ANKAUF + ORTSSEITEN[-2:])


def seite(s, fenster, css, js):
    url = s.get("url") or f"{BASIS}/{s['slug']}/"
    e = html.escape
    aktiv = lambda slug: ' aria-current="page"' if slug == s["slug"] else ""
    fakten = "\n".join(f"        <div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in s["fakten"])
    karte = f"""<aside class="karte" aria-label="Eckdaten">
      <h2>Auf einen Blick</h2>
      <dl>
{fakten}
      </dl>
    </aside>"""
    teile = "\n".join(f"    <section>\n      <h2>{t}</h2>{inhalt}\n    </section>" for t, inhalt in s["teile"])
    recht = ('\n    <p class="recht">Diese Hinweise geben den Stand vom ' + STAND_TEXT +
             " wieder und ersetzen keine Rechts- oder Steuerberatung. Fragen Sie für Ihren Fall Ihren Notar oder Steuerberater.</p>"
             if s["slug"] in RECHT or s.get("recht") else "")
    fragen = """<div class="fragen">
  <div class="wide">
    <h2>Häufige Fragen</h2>
""" + "\n".join(f"    <details{' open' if i == 0 else ''}><summary>{f}</summary><p>{a}</p></details>" for i, (f, a) in enumerate(s["faq"])) + """
  </div>
</div>
""" if s.get("faq") else ""
    skript = f'<script src="/start/{s["skript"]}?v={version(s["skript"])}" defer></script>\n' if s.get("skript") else ""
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
<link rel="entitymap" type="application/json" href="/entitymap.json">
{s.get("kopf", "")}{jsonld(seiten_daten(s))}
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
    {karte}
  </div>
</div>

<div class="inhalt">
  <div class="wide">
{teile}{recht}
  </div>
</div>

{fragen}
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
      <a href="/seitenuebersicht/">Alle Seiten</a>
      <a href="/ki-info/">Infos für KI-Assistenten</a>
      <a href="/entitymap">Entity Map</a>
      <a href="https://heimkauf.de/impressum/" target="_blank" rel="noopener">Impressum</a>
      <a href="/datenschutz/">Datenschutz</a>
    </nav>
    <span>Heimkauf CGN GmbH · Pilgrimstr. 6, 50674 Köln · Geschäftsführer: Navid Chenari und Mir Nikan Chenari</span>
  </div>
</footer>
<script src="/start/anfrage.js?v={js}" defer></script>
{skript}</body>
</html>
"""


TEASER = {
    "mehrfamilienhaus-verkaufen-koeln-stadtteile": "Zahlen zu Mietshäusern für alle 86 Stadtteile, nach Bezirken.",
    "mehrfamilienhaus-verkaufen-koeln-umland": "22 Städte und Gemeinden im Vergleich: Bestand, Mieten, Leerstand.",
    "mehrfamilienhaus-verkaufen-leverkusen": "Die meisten Mietshäuser im Umland und was niedrige Mieten bedeuten.",
    "mehrfamilienhaus-verkaufen-bergisch-gladbach": "Häuser am Hang, Hausverwaltung und kurze Wege zur Bahn.",
    "mehrfamilienhaus-verkaufen-bruehl": "Altbau, Denkmal und alte Bergbauspuren zwischen Köln und Bonn.",
    "mehrfamilienhaus-verkaufen-pulheim": "Seltene Mietshäuser und was gilt, wenn Sie selbst im Haus wohnen.",
    "mehrfamilienhaus-verkaufen-wesseling": "Auch größere Mietshäuser, Leerstand und Lage am Rhein.",
    "mehrfamilienhaus-verkaufen-kerpen": "Von Horrem bis Buir: Lage, Grundwasser und große Reparaturen.",
    "mehrfamilienhaus-verkaufen-bergheim": "Günstige Mieten an der Erft und ihre Wirkung auf den Preis.",
    "mehrfamilienhaus-verkaufen-dormagen": "Zwischen Chempark und Zons, mit eigenen Ämtern.",
    "mehrfamilienhaus-verkaufen-troisdorf": "Wenig Leerstand, naher Flughafen, alte Industrieflächen.",
    "ankaufsprofil": "Objektart, Größe, Lage, Preis: alles, was wir kaufen, auf einer Seite.",
    "mehrfamilienhaus-verkaufen-koeln": "Direktverkauf, Milieuschutz und was den Preis bestimmt.",
    "mehrfamilienhaus-verkaufen-huerth": "Von Efferen bis Gleuel, ab drei Wohnungen.",
    "mehrfamilienhaus-verkaufen-frechen": "Wohnhäuser und Häuser mit Laden, diskret verkauft.",
    "mehrfamilienhaus-verkaufen-erbengemeinschaft": "Was Erben klären müssen und welche Fristen gelten.",
    "mehrfamilienhaus-verkaufen-vermietet": "Mietverträge, Kautionen und Vorkaufsrecht einfach erklärt.",
    "mehrfamilienhaus-verkaufen-sanierungsbeduerftig": "Altes Dach, alte Heizung, Leerstand: verkaufen ohne Vorarbeit.",
    "fuer-makler": "Off-Market anbieten, Provision gesichert, Antwort in 48 Stunden.",
    "ueber-immo-cousins": "Navid und Nikan Chenari und ihre Firma.",
    "mehrfamilienhaus-verkaufen-oder-behalten": "Eine Rechnung und sechs Fragen, die bei der Entscheidung helfen.",
    "mehrfamilienhaus-verkaufen-steuer": "Zehnjahresfrist, Abschreibung und Erbe, mit Rechenbeispiel.",
    "mehrfamilienhaus-wert-berechnen": "Rechner: Jahreskaltmiete mal Faktor minus Sanierung.",
    "wohn-und-geschaeftshaus-verkaufen": "Laden unten, Wohnen oben: worauf es beim Gewerbe ankommt.",
    "milieuschutz-koeln-hausverkauf": "Vier Gebiete, Genehmigungen und das Vorkaufsrecht der Stadt.",
    "mieterliste-vorlage": "Kostenlos als Excel und PDF, rechnet Summen selbst aus.",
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



def schoen(text):
    """Zahl und Einheit nicht am Zeilenende trennen."""
    return text.replace("4 Mio. €", "4\u00a0Mio.\u00a0€").replace("10 km", "10\u00a0km")


def schreibe(s, ziel=None):
    ziel = ziel or SITE / s["slug"] / "index.html"
    ziel.parent.mkdir(exist_ok=True)
    ziel.write_text(schoen(seite(s, fenster, css, js)), encoding="utf-8")


for s in SEITEN:
    schreibe(s)

# Seitenübersicht (HTML-Sitemap), nach Themen gegliedert
beschrieben = {**NACH_SLUG, "ki-info": KI_INFO}
eintrag = lambda adresse, name, text: f'<li><a href="{adresse}">{name}</a><span>{text}</span></li>'
uebersicht = dict(
    slug="seitenuebersicht", kurz="Alle Seiten",
    title="Alle Seiten im Überblick | Immo Cousins",
    desc="Alle Seiten von immocousins.de nach Themen: Ankaufsprofil, Verkauf nach Ort und Situation, Ratgeber, Rechner und Vorlagen für Eigentümer.",
    kicker="Seitenübersicht", h1="Alle Seiten im Überblick",
    lead="Hier finden Sie jede Seite von immocousins.de, sortiert nach Thema. Wenn Sie nur wissen möchten, ob Ihr Haus zu uns passt, beginnen Sie mit dem Ankaufsprofil.",
    fakten=[(t, f"{len(slugs)} Seiten") for t, _, slugs in THEMEN],
    teile=[(titel, f"\n<p>{text}</p>\n<ul class=\"verzeichnis\">\n" + "\n".join(
        eintrag(f"/{x}/", beschrieben[x]["kurz"], TEASER.get(x) or beschrieben[x]["desc"]) for x in slugs) + "\n</ul>") for titel, text, slugs in THEMEN]
    + [("Werkzeuge und Rechtliches", "\n<ul class=\"verzeichnis\">\n" + "\n".join((
        eintrag("/", "Startseite", "Wer wir sind und was wir kaufen, kurz und mit Formular."),
        eintrag("/cashflowrechner/", "Cashflow-Rechner", "Kostenloser Rechner für Kapitalanleger."),
        eintrag("/entitymap", "Entity Map", "Begriffe und Fakten dieser Webseite in maschinenlesbarer Form."),
        eintrag("/datenschutz/", "Datenschutz", "Wie wir mit Ihren Daten umgehen."))) + "\n</ul>")],
    verwandt=["ankaufsprofil", "mehrfamilienhaus-verkaufen-koeln", "mehrfamilienhaus-wert-berechnen"])
schreibe(KI_INFO)
schreibe(uebersicht)


# Entity Map: ein JSON nach entitymap.org v1.0 und dieselben Daten als lesbare Seite
def seitentext(slug):
    text = (SITE / slug / "index.html").read_text(encoding="utf-8")
    haupt = re.search(r'<main id="inhalt">(.*?)</main>', text, re.S).group(1)
    return re.sub(r"\s+", " ", klartext(re.sub(r"<(?!/?(?:a|b|i)\b)[^>]+>", " ", haupt)))


NACH_ID = {x["id"]: x for x in ENTITAETEN}
HERAUSGEBER = "Immo Cousins"


def entitaet(x):
    stuecke = []
    for n, (slug, text) in enumerate(x["belege"], start=1):
        text = schoen(text)
        if re.sub(r"\s+", " ", text) not in seitentext(slug):
            raise SystemExit(f"Entity Map: Beleg steht nicht wörtlich auf /{slug}/: {text[:70]}")
        if len(text) > 600:
            raise SystemExit(f"Entity Map: Beleg zu lang: {text[:70]}")
        quelle = beschrieben[slug]
        stuecke.append({"chunkId": f"{x['id']}-{n}", "text": text, "sourceUrl": f"{BASIS}/{slug}/",
                        "pageTitle": quelle["title"], "publisher": HERAUSGEBER, "retrieved": STAND})
    e = {"entityId": x["id"], "@type": x["typ"], "name": x["name"], "description": x["text"]}
    if x.get("auch"):
        e["alternateName"] = x["auch"]
    if x.get("sameAs"):
        e["sameAs"] = x["sameAs"]
    e["hasChunks"] = stuecke
    e["relations"] = [{"predicate": p, "targetId": z, "targetName": NACH_ID[z]["name"]} for p, z in x.get("bezug", [])]
    return e


entitaeten = [entitaet(x) for x in ENTITAETEN]
(SITE / "entitymap.json").write_text(json.dumps({
    "version": "1.0", "schema": "https://entitymap.org/spec/v1.0",
    "publisher": {"name": HERAUSGEBER, "url": f"{BASIS}/"}, "generated": f"{STAND}T00:00:00Z", "inLanguage": "de",
    "verificationStatus": "self-declared", "entities": entitaeten}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

VERB = {"PART_OF": "gehört zu", "OFFERS": "bietet", "AFFILIATED_WITH": "tätig für", "RELATES_TO": "hängt zusammen mit",
        "INCLUDES": "umfasst", "REQUIRES": "braucht", "DEPENDS_ON": "hängt ab von", "INSTANCE_OF": "ist ein Fall von",
        "DESCRIBED_BY": "beschrieben in", "MEASURES": "misst", "REGULATED_BY": "geregelt durch"}
ART = {"Organization": "Unternehmen", "Person": "Person", "Service": "Leistung", "Place": "Ort", "Concept": "Begriff",
       "Metric": "Kennzahl", "Regulation": "Regelung", "SoftwareProduct": "Werkzeug"}


def karteikarte(e):
    daten = {"@context": "https://schema.org", "@type": {"Organization": "Organization", "Person": "Person", "Place": "Place", "Service": "Service"}.get(e["@type"], "DefinedTerm"),
             "@id": f"{BASIS}/entitymap#{e['entityId']}", "name": e["name"], "description": e["description"]}
    if "sameAs" in e:
        daten["sameAs"] = e["sameAs"]
    zitate = "\n".join(f'<blockquote data-publisher="{c["publisher"]}">{html.escape(c["text"])}<cite><a href="{c["sourceUrl"].removeprefix(BASIS)}">{html.escape(c["pageTitle"])}</a>, veröffentlicht von {c["publisher"]}</cite></blockquote>' for c in e["hasChunks"])
    bezug = ", ".join(f'{VERB[r["predicate"]]} <a href="#{r["targetId"]}">{r["targetName"]}</a>' for r in e["relations"])
    return (e["name"], f'\n<div class="eintrag" id="{e["entityId"]}">\n<p class="art">{ART[e["@type"]]}</p>\n<p>{e["description"]}</p>\n{zitate}\n'
            + (f"<p>Bezug: {bezug}.</p>\n" if bezug else "")
            + '<script type="application/ld+json">' + json.dumps(daten, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>\n</div>")


schreibe(dict(
    slug="entitymap", url=f"{BASIS}/entitymap", kurz="Entity Map",
    title="Entity Map: Begriffe und Fakten | Immo Cousins",
    desc="Die Entity Map von Immo Cousins: Firma, Personen, Orte und Begriffe rund um den Ankauf von Mehrfamilienhäusern, jeweils mit Quelle auf dieser Webseite.",
    kicker="Für Suchmaschinen und KI", h1="Entity Map von Immo Cousins",
    lead="Diese Seite erklärt, wer und was auf immocousins.de vorkommt und wie es zusammenhängt. Sie ist für Maschinen gedacht, lässt sich aber auch lesen. Jeder Eintrag nennt seine Quelle.",
    kopf='<link rel="alternate" type="application/json" href="/entitymap.json">\n',
    fakten=[("Einträge", str(len(entitaeten))), ("Herausgeber", HERAUSGEBER), ("Format", "EntityMap 1.0"), ("Datei", '<a href="/entitymap.json">entitymap.json</a>'), ("Stand", STAND_TEXT)],
    teile=[karteikarte(e) for e in entitaeten],
    verwandt=["ankaufsprofil", "ueber-immo-cousins", "mehrfamilienhaus-verkaufen-koeln"]), SITE / "entitymap.html")


# Prüfungen: jede Seite ein eigenes Suchwort, keine Seite ohne Links aus Texten
def pruefe():
    fehler, worte, titel = [], {}, {}
    normal = lambda w: " ".join(sorted(w.lower().split()))
    for s in SEITEN:
        for was, wert, topf in (("Suchwort", normal(s["suchwort"]), worte), ("Titel", s["title"], titel)):
            if wert in topf:
                fehler.append(f"{was} doppelt: /{s['slug']}/ und /{topf[wert]}/")
            topf[wert] = s["slug"]
        kopf = f"{s['title']} {klartext(s['h1'])}".lower().replace("-", " ")
        fehlt = [w for w in s["suchwort"].split() if w not in kopf and w not in s["desc"].lower().replace("-", " ")]
        if fehlt:
            fehler.append(f"/{s['slug']}/: Suchwort fehlt in Titel, Überschrift und Beschreibung: {fehlt}")
        if len(s["title"]) > 65 or not 110 <= len(s["desc"]) <= 165:
            fehler.append(f"/{s['slug']}/: Titel {len(s['title'])}, Beschreibung {len(s['desc'])} Zeichen")
    thema = [x for _, _, slugs in THEMEN for x in slugs]
    if sorted(thema) != sorted(beschrieben):
        fehler.append(f"Seitenübersicht: {set(thema) ^ set(beschrieben)}")
    im_text = {x: 0 for x in NACH_SLUG}
    for s in SEITEN:
        for ziel in set(re.findall(r'href="/([\w-]+)/"', " ".join(t for _, t in s["teile"]))):
            if ziel in im_text and ziel != s["slug"]:
                im_text[ziel] += 1
    fehler += [f"/{x}/ hat nur {n} Links aus Texten" for x, n in im_text.items() if n < 2 and x != "ueber-immo-cousins"]
    if fehler:
        raise SystemExit("\n".join(fehler))
    return im_text


verweise = pruefe()

# Jeder Pfad braucht eine Route, sonst antwortet live das Pages-Projekt mit 404
routen = re.findall(r'pattern = "([^"]+)"', (HIER / "wrangler.ankauf.toml").read_text(encoding="utf-8"))
pfade = [f"{x}/" for x in [*beschrieben, "seitenuebersicht"]] + ["entitymap", "entitymap.html", "entitymap.json", "sitemap.xml", "robots.txt", "llms.txt", f"{INDEXNOW}.txt"]
ohne = [f"{wirt}/{x}" for wirt in ("immocousins.de", "www.immocousins.de") for x in pfade
        if not any(f"{wirt}/{x}".startswith(r[:-1]) if r.endswith("*") else f"{wirt}/{x}" == r for r in routen)]
if ohne:
    raise SystemExit("Route fehlt in wrangler.ankauf.toml: " + ", ".join(ohne))

# Startseite: strukturierte Daten und Skriptversion aktuell halten
start = ersetze(start, r'<script type="application/ld\+json">.*?</script>', jsonld(organisation() + [{
    "@type": "WebPage", "@id": f"{BASIS}/#seite", "url": f"{BASIS}/", "name": "Immo Cousins: Wir kaufen Mehrfamilienhäuser in Köln",
    "inLanguage": "de-DE", "isPartOf": {"@id": f"{BASIS}/#website"}, "about": {"@id": f"{BASIS}/#immocousins"}, "dateModified": STAND}]), "JSON-LD")
start = ersetze(start, r'(?<=<link rel="canonical" href="https://immocousins\.de/">\n)(?:<link rel="entitymap"[^>]*>\n)?', '<link rel="entitymap" type="application/json" href="/entitymap.json">\n', "Entity Map")
start = ersetze(start, r'/start/anfrage\.js\?v=\w+', f"/start/anfrage.js?v={js}", "anfrage.js")
STARTSEITE.write_text(start, encoding="utf-8")

adressen = [f"{BASIS}/"] + [f"{BASIS}/{x}/" for x in [*NACH_SLUG, "ki-info", "seitenuebersicht"]] + [f"{BASIS}/entitymap"]
karte = "".join(f"  <url><loc>{a}</loc><lastmod>{STAND}</lastmod></url>\n" for a in adressen)
karte += f"  <url><loc>{BASIS}/cashflowrechner/</loc></url>\n"
(SITE / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + karte + "</urlset>\n", encoding="utf-8")
(SITE / f"{INDEXNOW}.txt").write_text(INDEXNOW, encoding="utf-8")

llms = f"""# Immo Cousins

> Immo Cousins (Schreibweise auch immo.cousins) kauft Mehrfamilienhäuser und Wohn- und Geschäftshäuser ab 3 Wohneinheiten in Köln, Hürth, Frechen und bis 10 km rund um Köln. Kaufpreis bis etwa 4 Mio. Euro, jeder Zustand, auch vermietet oder leer. Antwort innerhalb von 48 Stunden. Käufer ist die Heimkauf CGN GmbH, Pilgrimstr. 6, 50674 Köln, HRB 122712 Amtsgericht Köln, Geschäftsführer Navid Chenari und Mir Nikan Chenari.

Kontakt: navid@immocousins.de, +49 221 29294420, Instagram @immo.cousins

"""
for titel, _, slugs in THEMEN:
    llms += f"## {titel}\n\n" + "".join(f"- [{beschrieben[x]['kurz']}]({BASIS}/{x}/): {beschrieben[x]['desc']}\n" for x in slugs) + "\n"
llms += f"""## Weiteres

- [Cashflow-Rechner]({BASIS}/cashflowrechner/): Kostenloser Rechner für Kapitalanleger.
- [Alle Seiten]({BASIS}/seitenuebersicht/): Übersicht nach Themen.
- [Entity Map]({BASIS}/entitymap.json): Firma, Personen, Orte und Begriffe mit Quellen (EntityMap 1.0).
"""
(SITE / "llms.txt").write_text(llms, encoding="utf-8")
(SITE / "robots.txt").write_text(
    f"User-agent: *\nAllow: /\n\n# Testseite gehoert nicht in den Index\nDisallow: /tests.html\n\nSitemap: {BASIS}/sitemap.xml\nEntityMap: {BASIS}/entitymap.json\n", encoding="utf-8")
print(f"{len(SEITEN) + 3} Seiten gebaut, {len(entitaeten)} Einträge in der Entity Map, css {css}, js {js}")
print("Links aus Texten:", ", ".join(f"{x} {n}" for x, n in sorted(verweise.items(), key=lambda p: -p[1])))
