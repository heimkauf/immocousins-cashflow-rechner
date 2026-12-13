#!/usr/bin/env python3
"""Erzeugt statische Seiten je Kölner Stadtteil (86) und eine Uebersicht.

Grenzen der Stadtteile: Vereinigung der Bodenrichtwert-Zonen je Ortsteil (Feld ORTST,
Bodenrichtwerte NRW, dl-de/zero-2-0). Preise: Standardwert der Lage je Adresse
(Vergleichsobjekt der Art, siehe shared/wert.js) mal Lagefaktor (fe/fh) aus
tools/build_data.py. Kennzahlen = Median ueber alle Adressen des Stadtteils.

Ausgabe:
  preisatlas/koeln/<slug>/index.html   je Stadtteil
  preisatlas/koeln/stadtteile/index.html
  daten/koeln/<jahr>.1/stadtteile.json Kennzahlen (auch fuer Tests)
  sitemap.xml                          Eintraege werden ersetzt (zwischen den Markern)

Aufruf: python3 -I tools/build_veedel.py --brw <BRW_2026_Polygon> [--stand 2026.1]
Keine Behoerde nennen (Wortlaut "abgeleitet aus echten, notariell beurkundeten Kaufpreisen").
"""
import argparse, collections, html, json, math, os, re, statistics, subprocess

RAMP = ['#fff1a8', '#fdd384', '#f8ac6c', '#ee8059', '#d85559', '#b03a63', '#6f2a62']
BASIS_URL = 'https://immocousins.de'
MIN_STRASSE = 6          # Adressen je Strasse fuer die Bestenliste
NAMEN = {'Altstadt/Nord': 'Altstadt-Nord', 'Altstadt/Süd': 'Altstadt-Süd', 'Neustadt/Nord': 'Neustadt-Nord', 'Neustadt/Süd': 'Neustadt-Süd'}


def slug(n):
    s = n.lower().replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue').replace('ß', 'ss')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def schoen(s):
    """Wie schoen() in shared/suche.js."""
    s = re.sub(r'str\.(?=\s|$)', 'straße', s)
    s = re.sub(r'Str\.(?=\s|$)', 'Straße', s)
    return re.sub(r' Po$', ' (Porz)', s)


def de(n, nachkomma=0):
    t = f'{n:,.{nachkomma}f}'
    return t.replace(',', 'X').replace('.', ',').replace('X', '.')


def runde10(x):
    return int(round(x / 10.0) * 10)


def standardwerte(stand):
    js = ("import fs from 'fs'; import {standardwert, seite} from './shared/wert.js';"
          f"const K=JSON.parse(fs.readFileSync('daten/koeln/{stand}/koeff.json'));const Z=JSON.parse(fs.readFileSync('daten/koeln/{stand}/zonenwerte.json'));"
          "process.stdout.write(JSON.stringify(Z.map(z=>[standardwert(z,K), seite(z)])));")
    return json.loads(subprocess.run(['node', '--input-type=module', '-e', js], check=True, capture_output=True, text=True).stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--brw', required=True)
    ap.add_argument('--stand', default='2026.1')
    a = ap.parse_args()
    import shapefile
    from pyproj import Transformer
    from shapely.geometry import Point, shape
    from shapely.ops import unary_union
    from shapely.strtree import STRtree

    D = f'daten/koeln/{a.stand}/'
    lade = lambda f: json.load(open(D + f, encoding='utf-8'))
    Z, IDX, NAH = lade('zonenwerte.json'), lade('index.json'), lade('nahversorgung.json')
    SW = standardwerte(a.stand)
    jahr = int(a.stand.split('.')[0])

    # Stadtteile aus den Bodenrichtwert-Zonen
    teile = collections.defaultdict(list)
    for sr in shapefile.Reader(a.brw, encoding='utf-8').iterShapeRecords():
        d = sr.record.as_dict()
        if str(d['GESL']).startswith('05315') and d['ORTST']:
            teile[d['ORTST']].append(shape(sr.shape.__geo_interface__).buffer(0))
    namen = sorted(teile)
    G = [unary_union(teile[n]).buffer(1).buffer(-1) for n in namen]
    baum = STRtree(G)
    hin = Transformer.from_crs(4326, 25832, always_xy=True)
    zur = Transformer.from_crs(25832, 4326, always_xy=True)

    def stadtteil(lon, lat):
        x, y = hin.transform(lon, lat); p = Point(x, y)
        for k in baum.query(p):
            if G[k].covers(p): return int(k)
        return int(baum.nearest(p))

    # Adressen
    A = collections.defaultdict(list)       # stadtteil -> [(strasse, nr, lon, lat, we, wh, eigenW)]
    for f in sorted(os.listdir(D + 'hausnr')):
        for st, liste in json.load(open(D + 'hausnr/' + f, encoding='utf-8')).items():
            for q in liste:
                lon, lat = 6.7 + q[1] / 1e5, 50.8 + q[2] / 1e5
                fe, fh = (q[7], q[8]) if len(q) > 7 else (100, 100)
                de_ = q[5] if len(q) > 5 else 0
                dh_ = q[6] if len(q) > 5 else 0
                A[stadtteil(lon, lat)].append((st, q[0], lon, lat, SW[q[3]][0] * fe / 100, SW[q[4]][0] * fh / 100, q[3] if not de_ else None, SW[q[3]][1], not dh_))

    # POIs
    POI = collections.defaultdict(collections.Counter)
    zaehl = {'supermarket': 'Supermärkte', 'kindergarten': 'Kitas', 'school': 'Schulen', 'doctors': 'Arztpraxen',
             'pharmacy': 'Apotheken', 'tram_stop': 'Stadtbahn-Halte', 'station': 'Bahnhöfe', 'halt': 'Bahnhöfe',
             'restaurant': 'Restaurants', 'cafe': 'Cafés', 'playground': 'Spielplätze', 'park': 'Parks'}
    for liste in NAH['kat'].values():
        for _, lon, lat, art in liste:
            if art in zaehl: POI[stadtteil(lon, lat)][zaehl[art]] += 1

    # Kennzahlen
    med = lambda v: statistics.median(v) if v else None
    S = []
    for i, n in enumerate(namen):
        ad = A.get(i, [])
        if len(ad) < 20: continue
        we = sorted(x[4] for x in ad); wh = sorted(x[5] for x in ad)
        q = lambda v, p: v[min(len(v) - 1, int(p * len(v)))]
        strassen = collections.defaultdict(list)
        for x in ad: strassen[x[0]].append(x)
        sl = [(st, med([x[4] for x in v]), len(v), sorted(v, key=lambda x: x[1])[len(v) // 2]) for st, v in strassen.items() if len(v) >= MIN_STRASSE]
        sl.sort(key=lambda s: -s[1])
        lagen = collections.Counter(x[6] for x in ad if x[6] is not None)
        seiten = collections.Counter(x[7] for x in ad)
        c = G[i].representative_point(); clon, clat = zur.transform(c.x, c.y)
        mitte = min(ad, key=lambda x: (x[2] - clon) ** 2 + (x[3] - clat) ** 2)
        S.append({
            'name': NAMEN.get(n, n), 'roh': n, 'slug': slug(NAMEN.get(n, n)), 'i': i, 'adressen': len(ad),
            'wohnung': runde10(med(we)), 'haus': runde10(med(wh)),
            'wohnung_p25': runde10(q(we, .25)), 'wohnung_p75': runde10(q(we, .75)),
            'haus_p25': runde10(q(wh, .25)), 'haus_p75': runde10(q(wh, .75)),
            'teuer': [(schoen(s[0]), runde10(s[1]), s[3][0]) for s in sl[:5]],
            'guenstig': [(schoen(s[0]), runde10(s[1]), s[3][0]) for s in sl[-5:][::-1]] if len(sl) >= 10 else [],
            'roh_strassen': {schoen(s[0]): s[0] for s in sl},
            'lagen': [(Z[k]['n'], runde10(SW[k][0]), m) for k, m in lagen.most_common(4)],
            'eigene_lage': round(100 * sum(lagen.values()) / len(ad)),
            'eigene_lage_haus': round(100 * sum(1 for x in ad if x[8]) / len(ad)),
            'seite': seiten.most_common(1)[0][0],
            'mitte': (mitte[0], mitte[1]),
            'poi': dict(POI.get(i, {})),
        })
    S.sort(key=lambda s: -s['wohnung'])
    for r, s in enumerate(S, 1): s['rang'] = r
    alle = [s['wohnung'] for s in S]
    lo, hi = min(alle), max(alle)
    farbe = lambda v: RAMP[min(len(RAMP) - 1, int((v - lo) / (hi - lo + 1e-9) * len(RAMP)))]
    nach_i = {s['i']: s for s in S}
    for s in S:
        g = G[s['i']].buffer(25)
        s['nachbarn'] = sorted((nach_i[int(k)]['name'], nach_i[int(k)]['slug'], nach_i[int(k)]['wohnung'])
                               for k in baum.query(g) if int(k) != s['i'] and int(k) in nach_i and G[int(k)].intersects(g))

    # Karte (SVG) aller Stadtteile
    gesamt = unary_union(G).bounds
    bx0, by0, bx1, by1 = gesamt
    W = 360; H = round(W * (by1 - by0) / (bx1 - bx0))
    pfade = {}
    for s in S:
        geo = G[s['i']].simplify(40)
        polys = [geo] if geo.geom_type == 'Polygon' else list(geo.geoms)
        d = ''
        for p in polys:
            for ring in [p.exterior]:
                pts = [(round((x - bx0) / (bx1 - bx0) * W, 1), round((by1 - y) / (by1 - by0) * H, 1)) for x, y in ring.coords]
                d += 'M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'Z'
        pfade[s['slug']] = d

    def karte(aktiv=None):
        teile_svg = ''.join(f'<a href="/preisatlas/koeln/{s["slug"]}/" aria-label="{html.escape(s["name"])}"><path d="{pfade[s["slug"]]}" fill="{farbe(s["wohnung"])}"{" class=\"an\"" if s["slug"] == aktiv else ""}/></a>' for s in S)
        oben = f'<path d="{pfade[aktiv]}" class="rand"/>' if aktiv else ''
        return f'<svg class="koeln" viewBox="0 0 {W} {H}" role="img" aria-label="Karte der Kölner Stadtteile nach Preis">{teile_svg}{oben}</svg>'

    # Preisentwicklung
    def trend(seite):
        r = IDX['werte']['1'][seite]; n = len(r) - 1
        ww, hh = 300, 70; mn, mx = min(r) - 3, max(r) + 3
        pts = ' '.join(f'{round(k * ww / n, 1)},{round(hh - (v - mn) / (mx - mn) * hh, 1)}' for k, v in enumerate(r))
        jahr_pct = (r[n] / r[n - 2] - 1) * 100
        return pts, r[n] - 100, jahr_pct

    css = '/preisatlas/veedel.css'
    kopf = lambda titel, beschr, url, extra='': f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titel)}</title>
<meta name="description" content="{html.escape(beschr)}">
<link rel="canonical" href="{BASIS_URL}{url}">
<meta property="og:title" content="{html.escape(titel)}">
<meta property="og:description" content="{html.escape(beschr)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{BASIS_URL}{url}">
<meta property="og:image" content="{BASIS_URL}/preisatlas/og-koeln.jpg">
<meta property="og:locale" content="de_DE">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/preisatlas/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/schrift/dm-sans/dm-sans.css">
<link rel="stylesheet" href="/shared/seite.css">
<link rel="stylesheet" href="{css}">
{extra}</head>
<body>
<header class="kopfzeile"><a href="/">immo.cousins</a><nav><a href="/preisatlas/koeln/">Preisatlas</a><a href="/preisatlas/koeln/stadtteile/">Stadtteile</a><a href="/konto/">Mein Konto</a></nav></header>
<main>
'''
    fuss = f'''</main>
<footer class="fuss"><a href="/preisatlas/methodik/">Methodik</a><a href="/datenschutz/">Datenschutz</a><a href="/nutzungsbedingungen/">Nutzungsbedingungen</a><a href="/impressum/">Impressum</a></footer>
</body>
</html>
'''
    stand_txt = f'01.01.{jahr}'
    atlas = lambda st, nr: '/preisatlas/koeln/#a=' + html.escape(f'{schoen(st)} {nr}').replace(' ', '%20')

    for s in S:
        pts, seit2020, jp = trend(s['seite'])
        rh = 'linksrheinisch' if s['seite'] == 'l' else 'rechtsrheinisch'
        titel = f'Immobilienpreise {s["name"]} {jahr}: Preis pro m² | immo.cousins'
        beschr = f'Was kosten Wohnungen und Häuser in Köln-{s["name"]}? Wohnung im Schnitt {de(s["wohnung"])} €/m², Haus {de(s["haus"])} €/m² (Stand {stand_txt}). Mit teuersten Straßen und Wert-Rechner.'
        faq = [
            (f'Was kostet eine Wohnung in {s["name"]}?', f'Eine typische Bestandswohnung (70 m², Baujahr 1975, normaler Zustand) kostet in {s["name"]} im Mittel rund {de(s["wohnung"])} € pro m², also etwa {de(round(s["wohnung"] * 70, -3))} €. Die Hälfte der Adressen liegt zwischen {de(s["wohnung_p25"])} und {de(s["wohnung_p75"])} €/m².'),
            (f'Was kostet ein Haus in {s["name"]}?', f'Ein typisches Haus (130 m² Wohnfläche, Baujahr 1975) liegt in {s["name"]} bei rund {de(s["haus"])} € pro m² Wohnfläche, also etwa {de(round(s["haus"] * 130, -3))} €.'),
            (f'Wie haben sich die Preise in {s["name"]} entwickelt?', f'Für Wohnungen im {rh}en Köln liegen die Preise {"+" if seit2020 >= 0 else "−"}{abs(seit2020)} % über 2020; im letzten Jahr {"+" if jp >= 0 else "−"}{de(abs(jp), 1)} %.'),
            (f'Wie genau sind die Werte?', 'Die Werte sind abgeleitet aus echten, notariell beurkundeten Kaufpreisen und auf ein Vergleichsobjekt umgerechnet. Sie ersetzen kein Gutachten. Für deine Adresse rechnet der Preisatlas mit deinen Angaben genauer.'),
        ]
        ld = json.dumps([
            {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': f, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for f, t in faq]},
            {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Preisatlas Köln', 'item': f'{BASIS_URL}/preisatlas/koeln/'},
                {'@type': 'ListItem', 'position': 2, 'name': 'Stadtteile', 'item': f'{BASIS_URL}/preisatlas/koeln/stadtteile/'},
                {'@type': 'ListItem', 'position': 3, 'name': s['name'], 'item': f'{BASIS_URL}/preisatlas/koeln/{s["slug"]}/'}]},
        ], ensure_ascii=False)
        strassen_html = lambda liste: ''.join(f'<li><a href="{atlas(s["roh_strassen"][n], nr)}">{html.escape(n)}</a><b>{de(v)} €/m²</b></li>' for n, v, nr in liste)
        poi = s['poi']
        poi_html = ''.join(f'<div><b>{poi.get(k, 0)}</b><span>{k}</span></div>' for k in ('Supermärkte', 'Kitas', 'Schulen', 'Arztpraxen', 'Apotheken', 'Stadtbahn-Halte', 'Restaurants', 'Spielplätze') if poi.get(k))
        verteilung = max(1, hi - lo)
        seite_html = kopf(titel, beschr, f'/preisatlas/koeln/{s["slug"]}/', f'<script type="application/ld+json">{ld}</script>\n') + f'''<p class="klein"><a href="/preisatlas/koeln/stadtteile/">Alle Stadtteile</a> · Köln</p>
<h1>Immobilienpreise {html.escape(s["name"])}</h1>
<p class="lead">Was Wohnungen und Häuser in Köln-{html.escape(s["name"])} kosten, Stand {stand_txt}. Abgeleitet aus echten, notariell beurkundeten Kaufpreisen.</p>
<div class="kpi">
 <div class="karte"><div class="klein">Wohnung, Preis pro m²</div><div class="zahl">{de(s["wohnung"])} €</div><div class="klein">meist {de(s["wohnung_p25"])} bis {de(s["wohnung_p75"])} €</div>{'<div class="nb-hinweis">Geschätzt aus Nachbarlagen</div>' if s["eigene_lage"] < 50 else ''}</div>
 <div class="karte"><div class="klein">Haus, Preis pro m²</div><div class="zahl">{de(s["haus"])} €</div><div class="klein">meist {de(s["haus_p25"])} bis {de(s["haus_p75"])} €</div>{'<div class="nb-hinweis">Geschätzt aus Nachbarlagen</div>' if s["eigene_lage_haus"] < 50 else ''}</div>
 <div class="karte"><div class="klein">Rang in Köln (Wohnung)</div><div class="zahl">{s["rang"]} <small>von {len(S)}</small></div><div class="klein">1 = teuerster Stadtteil</div></div>
</div>
<div class="skala" aria-hidden="true"><i style="left:{round((s["wohnung"] - lo) / verteilung * 100, 1)}%"></i></div>
<p class="klein">Günstigster Stadtteil {de(lo)} €/m² · teuerster {de(hi)} €/m². Vergleichsobjekt: Wohnung 70 m² bzw. Haus 130 m², Baujahr 1975, normaler Zustand.{' Für einen Teil der Adressen gibt es zu wenige Verkäufe vor Ort; dort ist der Wert aus den nächsten Vergleichslagen geschätzt und ungenauer.' if min(s["eigene_lage"], s["eigene_lage_haus"]) < 50 else ''}</p>
<a class="btn p gross" href="{atlas(*s["mitte"])}">Wert deiner Immobilie in {html.escape(s["name"])} berechnen</a>
<div class="zwei-sp">
 <section><h2>Teuerste Straßen</h2><ol class="str">{strassen_html(s["teuer"])}</ol></section>
 {f'<section><h2>Günstigste Straßen</h2><ol class="str">{strassen_html(s["guenstig"])}</ol></section>' if s["guenstig"] else ''}
</div>
<p class="klein">Preis pro m² für eine typische Wohnung, Median der Adressen einer Straße (ab {MIN_STRASSE} Adressen).</p>
<h2>Preisentwicklung</h2>
<div class="trend"><svg viewBox="0 0 300 70" preserveAspectRatio="none" role="img" aria-label="Preisindex Wohnungen {rh} seit 2020"><polyline points="{pts}" fill="none" stroke="#0c5c56" stroke-width="2.5" vector-effect="non-scaling-stroke"/></svg>
<p>{"+" if seit2020 >= 0 else "−"}{abs(seit2020)} % seit 2020 · {"+" if jp >= 0 else "−"}{de(abs(jp), 1)} % im letzten Jahr</p><p class="klein">Marktindex für Wohnungen im {rh}en Köln, kein Verlauf dieses einzelnen Stadtteils.</p></div>
{f'<h2>Im Stadtteil</h2><div class="poi">{poi_html}</div><p class="klein">Zählung aus OpenStreetMap (© OpenStreetMap-Mitwirkende, ODbL).</p>' if poi_html else ''}
<h2>Lage auf der Karte</h2>
<div class="kartenbox">{karte(s["slug"])}<div class="leg"><span>{de(lo)} €</span><i></i><span>{de(hi)} €/m²</span></div></div>
{f'<h2>Nachbar-Stadtteile</h2><ul class="nb">' + ''.join(f'<li><a href="/preisatlas/koeln/{sl}/">{html.escape(n)}</a><span>{de(w)} €/m²</span></li>' for n, sl, w in s["nachbarn"]) + '</ul>' if s["nachbarn"] else ''}
<h2>Häufige Fragen</h2>
{''.join(f'<details class="karte"><summary><b>{html.escape(f)}</b></summary><p>{html.escape(t)}</p></details>' for f, t in faq)}
<div class="cta karte"><h2>Du willst in {html.escape(s["name"])} verkaufen?</h2><p>Wir kaufen Immobilien in Köln direkt an. Ankaufsangebot in 48 Stunden, ohne Makler.</p><a class="btn p" href="/ankauf/?von=stadtteil-{s["slug"]}">Ankaufsangebot anfragen</a><p class="hinweis">Wir kaufen selbst Immobilien an. Ein Ankaufsangebot kann vom Schätzwert abweichen.</p></div>
<p class="hinweis">Schätzung auf Basis von Marktdaten, Stand {stand_txt}. Kein Gutachten, keine Anlage-, Steuer- oder Rechtsberatung. Grenzen der Stadtteile näherungsweise. <a href="/preisatlas/methodik/">So rechnen wir</a>.</p>
''' + fuss
        os.makedirs(f'preisatlas/koeln/{s["slug"]}', exist_ok=True)
        open(f'preisatlas/koeln/{s["slug"]}/index.html', 'w', encoding='utf-8').write(seite_html)

    # Uebersicht
    zeilen = ''.join(f'<li><a href="/preisatlas/koeln/{s["slug"]}/"><span class="n">{s["rang"]}</span><b>{html.escape(s["name"])}</b><span class="bar"><i style="width:{round(s["wohnung"] / hi * 100, 1)}%;background:{farbe(s["wohnung"])}"></i></span><span class="w">{de(s["wohnung"])} €</span><span class="w h">{de(s["haus"])} €</span></a></li>' for s in S)
    titel = f'Immobilienpreise Köln {jahr}: alle 86 Stadtteile im Vergleich | immo.cousins'
    beschr = f'Preis pro m² für Wohnungen und Häuser in allen Kölner Stadtteilen, Stand {stand_txt}. Von {S[-1]["name"]} ({de(lo)} €) bis {S[0]["name"]} ({de(hi)} €).'
    ueb = kopf(titel, beschr, '/preisatlas/koeln/stadtteile/') + f'''<h1>Immobilienpreise in allen Kölner Stadtteilen</h1>
<p class="lead">Preis pro m² für eine typische Wohnung und ein typisches Haus, Stand {stand_txt}. Abgeleitet aus echten, notariell beurkundeten Kaufpreisen.</p>
<div class="kartenbox">{karte()}<div class="leg"><span>{de(lo)} €</span><i></i><span>{de(hi)} €/m²</span></div></div>
<a class="btn p gross" href="/preisatlas/koeln/">Eigene Adresse berechnen</a>
<div class="tab-kopf"><span>Stadtteil</span><span class="w">Wohnung</span><span class="w h">Haus</span></div>
<ol class="rang">{zeilen}</ol>
<p class="klein">Wohnung: 70 m², Baujahr 1975. Haus: 130 m² Wohnfläche, Baujahr 1975. Jeweils normaler Zustand, Median aller Adressen des Stadtteils. Grenzen der Stadtteile näherungsweise.</p>
''' + fuss
    os.makedirs('preisatlas/koeln/stadtteile', exist_ok=True)
    open('preisatlas/koeln/stadtteile/index.html', 'w', encoding='utf-8').write(ueb)

    json.dump([{k: s[k] for k in ('name', 'slug', 'rang', 'adressen', 'wohnung', 'haus', 'wohnung_p25', 'wohnung_p75', 'haus_p25', 'haus_p75', 'eigene_lage', 'eigene_lage_haus')} for s in S],
              open(D + 'stadtteile.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

    # Sitemap
    sm = open('sitemap.xml', encoding='utf-8').read()
    sm = re.sub(r'\n  <!-- stadtteile -->.*<!-- /stadtteile -->', '', sm, flags=re.S)
    eintraege = ''.join(f'\n  <url><loc>{BASIS_URL}/preisatlas/koeln/{s}/</loc><lastmod>{jahr}-01-01</lastmod></url>' for s in ['stadtteile'] + [x['slug'] for x in S])
    sm = sm.replace('</urlset>', f'  <!-- stadtteile -->{eintraege}\n  <!-- /stadtteile -->\n</urlset>')
    open('sitemap.xml', 'w', encoding='utf-8').write(sm)
    print(len(S), 'Stadtteile;', 'teuerster', S[0]['name'], S[0]['wohnung'], '; guenstigster', S[-1]['name'], S[-1]['wohnung'])


if __name__ == '__main__':
    main()
