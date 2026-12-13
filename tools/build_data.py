#!/usr/bin/env python3
"""Erzeugt die Daten des Preisatlas Koeln fuer einen Jahrgang.

Eingaben (offene Daten, Lizenz dl-de/zero-2-0 bzw. CC BY 4.0):
  --irw      Shapefile der Immobilienrichtwerte (ohne Endung), Stichtag 01.01.<jahr>
  --gebref   Gebaeudereferenzen Koeln als Textdatei (Semikolon, EPSG:25832)
  --plz      GeoNames-Postleitzahlen DE.txt (CC BY 4.0)
  --brw      optional: Shapefile der Bodenrichtwerte NRW (ohne Endung), gleicher Stichtag
Ausgabe: daten/koeln/<jahr>.1/
  zonen.json        Lagen mit Grenzen (GeoJSON, lon/lat)
  zonenwerte.json   dieselben Lagen ohne Grenzen (fuer Functions und Tests)
  orte.json         PLZ-Mittelpunkte
  strassen.json     [name, schluessel, dx, dy, etw, haus, de, dh, bbox]
  hausnr/<s>.json   {strasse: [[nr, dx, dy, etw, haus, (de, dh)], ...]}
  pruefbericht.json Kennzahlen fuer die Sichtpruefung
dx/dy = (lon-6.7)*1e5, (lat-50.8)*1e5; etw/haus = Index der Lage in zonen.json;
de/dh = Entfernung zur naechsten Lage in 100 m, falls die Adresse in keiner liegt.
fe/fh = Lagefaktor in Prozent fuer Adressen ohne eigene Lage (nur mit --brw):
  Schaetzung aus den zwei naechsten Lagen (Gewicht 1/Abstand^2, mindestens 200 m),
  angepasst ueber das Bodenpreisniveau: ln s = ln s_j + LAMBDA * beta * (ln b_adresse - ln b_j).
  beta = Steigung ln(Standardwert) ~ ln(Bodenwert) ueber alle Lagen einer Art.
  Faktor = Schaetzung / Standardwert der naechsten Lage, begrenzt auf 70-130 %.
  Gewaehlt per Leave-one-out (tools/build_data.py --brw, siehe pruefbericht.json):
  Fehler (RMSE, log) Wohnung 0,110 -> 0,080, Haus 0,149 -> 0,100.

Aufruf: python3 -I tools/build_data.py --jahr 2026 --irw ... --gebref ... --plz ...
"""
import argparse, collections, json, math, os, re, statistics, subprocess

LAMBDA, NACHBARN, MIN_ABSTAND, F_MIN, F_MAX = 0.5, 2, 200, 0.70, 1.30
# Wohnungen: Bodenwert / GFZ^0,25 daempft dicht bebaute Lagen (hohe GFZ treibt den Bodenwert
# je m2 Grundstueck, nicht den Wohnungspreis). Leave-one-out kaum schlechter (0,084 statt 0,080).
GFZ_EXPONENT = {1: 0.25, 2: 0.0}
WOHN_NUTZUNG = ('WA', 'WR', 'WB', 'WS', 'MI', 'MK', 'MD', 'MU', 'W', 'M')

AMTLICHER_SCHLUESSEL_KOELN = '05315'


def norm(s):
    """Wie norm() in shared/suche.js - beide muessen gleich bleiben."""
    s = s.lower().replace('ß', 'ss')
    s = re.sub(r'stra(ss|ß)e', 'str', s)
    s = s.replace('str.', 'str')
    return re.sub(r'[^a-z0-9äöü]', '', s)


def datei_schluessel(name):
    n = norm(name)
    c = n[:1] or '_'
    return {'ä': 'a', 'ö': 'o', 'ü': 'u'}.get(c, c)


def nr_sortierung(a):
    m = re.match(r'(\d+)(.*)', a[0])
    return (int(m.group(1)) if m else 0, m.group(2) if m else a[0])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--jahr', required=True, type=int)
    ap.add_argument('--irw', required=True)
    ap.add_argument('--gebref', required=True)
    ap.add_argument('--plz', required=True)
    ap.add_argument('--brw', default=None)
    ap.add_argument('--aus', default=None)
    a = ap.parse_args()
    import shapefile
    from pyproj import Transformer
    from shapely.geometry import Point, shape
    from shapely.strtree import STRtree

    aus = a.aus or f'daten/koeln/{a.jahr}.1'
    os.makedirs(os.path.join(aus, 'hausnr'), exist_ok=True)
    tw = Transformer.from_crs(25832, 4326, always_xy=True)

    Z, G = [], []
    for sr in shapefile.Reader(a.irw, encoding='utf-8').iterShapeRecords():
        d = sr.record.as_dict()
        if not str(d['GESL']).startswith(AMTLICHER_SCHLUESSEL_KOELN):
            continue
        g = shape(sr.shape.__geo_interface__).buffer(0)
        z = {'id': d['WNUM'], 'n': d['NAME_IRW'], 't': int(d['TEILMA']), 'v': int(d['IMRW']),
             'bj': int(d['BJ']), 'wf': int(d['WHNFL']), 'gs': int(d['GSTAND']), 'ms': int(d['MIETS'] or 1)}
        if z['t'] == 1:
            z.update({'wa': int(d['WHNA']), 'ag': d['ANZG'], 'gl': int(d['GESLA'])})
        else:
            z.update({'fl': int(d['FLAE']), 'ke': int(d['KELLER'] or 1), 'ga': int(d['GART'] or 13)})
        Z.append(z); G.append(g)

    def lonlat(geom):
        geom = geom.simplify(2.5)
        polys = [geom] if geom.geom_type == 'Polygon' else list(geom.geoms)
        return {'type': 'MultiPolygon', 'coordinates': [
            [[[round(c, 5) for c in tw.transform(x, y)] for x, y in ring.coords]
             for ring in [p.exterior] + list(p.interiors)] for p in polys]}

    feats, werte = [], []
    for i, (z, g) in enumerate(zip(Z, G)):
        c = g.representative_point(); lo, la = tw.transform(c.x, c.y)
        p = dict(z, i=i, lx=round(lo, 5), ly=round(la, 5))
        feats.append({'type': 'Feature', 'id': i, 'properties': p, 'geometry': lonlat(g)})
        werte.append(p)
    dump(os.path.join(aus, 'zonen.json'), {'type': 'FeatureCollection', 'features': feats})
    dump(os.path.join(aus, 'zonenwerte.json'), werte)
    lagefaktor = bodenwert_modell(a.brw, aus, Z, G, shape, STRtree, Point) if a.brw else None

    baum = STRtree(G)
    S = {}
    for zeile in open(a.gebref, encoding='utf-8'):
        c = zeile.rstrip('\n').split(';')
        st, nr, zus = c[14], c[15], c[16]
        x, y = float(c[18]), float(c[19])
        p = Point(x, y); e = h = -1
        for k in baum.query(p):
            if G[k].covers(p):
                if Z[k]['t'] == 1: e = int(k)
                else: h = int(k)
        de = dh = 0
        if e < 0:
            e = min((k for k in range(len(G)) if Z[k]['t'] == 1), key=lambda k: G[k].distance(p))
            de = max(1, round(G[e].distance(p) / 100))
        if h < 0:
            h = min((k for k in range(len(G)) if Z[k]['t'] == 2), key=lambda k: G[k].distance(p))
            dh = max(1, round(G[h].distance(p) / 100))
        lo, la = tw.transform(x, y)
        fe = fh = 100
        if lagefaktor and de: fe = lagefaktor(p, 1)
        if lagefaktor and dh: fh = lagefaktor(p, 2)
        S.setdefault(st, []).append([nr + zus, round((lo - 6.7) * 1e5), round((la - 50.8) * 1e5), e, h]
                                    + ([de, dh] + ([fe, fh] if lagefaktor else []) if de or dh else []))
    schreibe_adressen(aus, S)

    plz = {}
    for zeile in open(a.plz, encoding='utf-8'):
        c = zeile.rstrip('\n').split('\t')
        if c[8][:5] == AMTLICHER_SCHLUESSEL_KOELN and c[1].startswith('5'):
            plz.setdefault(c[1], [round(float(c[10]), 5), round(float(c[9]), 5)])
    dump(os.path.join(aus, 'orte.json'), {'plz': plz})
    pruefbericht(aus, Z, S)


def standardwerte(aus):
    """Standardwert je Lage mit dem Rechenmodul des Browsers (eine Quelle fuer alle Zahlen)."""
    js = ("import fs from 'fs'; import {standardwert} from './shared/wert.js';"
          f"const K=JSON.parse(fs.readFileSync('{aus}/koeff.json'));const Z=JSON.parse(fs.readFileSync('{aus}/zonenwerte.json'));"
          "process.stdout.write(JSON.stringify(Z.map(z=>standardwert(z,K))));")
    return json.loads(subprocess.run(['node', '--input-type=module', '-e', js], check=True, capture_output=True, text=True).stdout)


def bodenwert_modell(pfad, aus, Z, G, shape, STRtree, Point):
    """Liefert lagefaktor(punkt, art) -> Prozent, siehe Kopf der Datei."""
    import shapefile
    B, BG = [], []
    for sr in shapefile.Reader(pfad, encoding='utf-8').iterShapeRecords():
        d = sr.record.as_dict()
        if not str(d['GESL']).startswith(AMTLICHER_SCHLUESSEL_KOELN) or d['ENTW'] != 'B' or d['NUTA'] not in WOHN_NUTZUNG:
            continue
        try: v = float(str(d['BRW']).replace(',', '.'))
        except ValueError: continue
        try: gfz = float(str(d['GFZ']).replace(',', '.')) or 1.0
        except ValueError: gfz = 1.0
        if v > 0: B.append((v, gfz)); BG.append(shape(sr.shape.__geo_interface__).buffer(0))
    bb = STRtree(BG)
    mass = lambda k, t: B[k][0] / B[k][1] ** GFZ_EXPONENT[t]

    def zonen_bodenwert(g, t):
        teile = sorted((mass(k, t), BG[k].intersection(g).area) for k in bb.query(g))
        teile = [t for t in teile if t[1] > 0]
        if not teile: return None
        ges, c = sum(f for _, f in teile), 0
        for v, f in teile:
            c += f
            if c >= ges / 2: return v

    def punkt_bodenwert(p, t):
        for k in bb.query(p):
            if BG[k].covers(p): return mass(k, t)
        k = bb.nearest(p)
        return mass(k, t) if BG[k].distance(p) <= 500 else None

    S = standardwerte(aus)
    zb = [zonen_bodenwert(g, Z[i]['t']) for i, g in enumerate(G)]
    beta, bericht = {}, {}
    for t in (1, 2):
        ix = [i for i in range(len(Z)) if Z[i]['t'] == t and zb[i]]
        xs = [math.log(zb[i]) for i in ix]; ys = [math.log(S[i]) for i in ix]
        mx, my = statistics.mean(xs), statistics.mean(ys)
        beta[t] = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        e0, e1 = [], []
        for i in ix:
            p = G[i].representative_point()
            nb = sorted((j for j in ix if j != i), key=lambda j: G[j].distance(p))[:NACHBARN]
            e0.append(math.log(S[i]) - math.log(S[nb[0]]))
            e1.append(math.log(S[i]) - schaetze(p, nb, zb[i], S, zb, G, beta[t]))
        rm = lambda e: round(math.sqrt(sum(x * x for x in e) / len(e)), 3)
        bericht[t] = {'beta': round(beta[t], 3), 'lagen': len(ix), 'loo_rmse_naechste_lage': rm(e0), 'loo_rmse_modell': rm(e1)}
    print('Bodenwert-Modell', json.dumps(bericht))
    bodenwert_modell.bericht = bericht
    art_ix = {t: [i for i in range(len(Z)) if Z[i]['t'] == t] for t in (1, 2)}

    def lagefaktor(p, t):
        nb = sorted(art_ix[t], key=lambda j: G[j].distance(p))[:NACHBARN]
        b = punkt_bodenwert(p, t)
        lam_beta = beta[t] if b else 0
        log_s = schaetze(p, nb, b, S, zb, G, lam_beta)
        f = math.exp(log_s) / S[nb[0]]
        return round(100 * min(F_MAX, max(F_MIN, f)))
    return lagefaktor


def schaetze(p, nb, b, S, zb, G, beta):
    """ln-Standardwert am Punkt p aus den Nachbarlagen nb, angepasst ueber den Bodenwert b."""
    w = [1 / max(MIN_ABSTAND, G[j].distance(p)) ** 2 for j in nb]
    werte = [math.log(S[j]) + (LAMBDA * beta * (math.log(b) - math.log(zb[j])) if b and zb[j] else 0) for j in nb]
    return sum(a * v for a, v in zip(w, werte)) / sum(w)


def schreibe_adressen(aus, S):
    strassen, dateien = [], collections.defaultdict(dict)
    for st in sorted(S):
        v = sorted(S[st], key=nr_sortierung)
        m = v[len(v) // 2]
        xs = [q[1] for q in v]; ys = [q[2] for q in v]
        k = datei_schluessel(st)
        strassen.append([st, k, m[1], m[2], m[3], m[4], (m[5] if len(m) > 5 else 0), (m[6] if len(m) > 5 else 0),
                         [min(xs), min(ys), max(xs), max(ys)], (m[7] if len(m) > 7 else 100), (m[8] if len(m) > 7 else 100)])
        dateien[k][st] = v
    dump(os.path.join(aus, 'strassen.json'), strassen)
    for k, d in dateien.items():
        dump(os.path.join(aus, 'hausnr', k + '.json'), d)


def pruefbericht(aus, Z, S):
    adr = [q for v in S.values() for q in v]
    bericht = {
        'lagen': len(Z),
        'lagen_wohnung': sum(1 for z in Z if z['t'] == 1),
        'lagen_haus': sum(1 for z in Z if z['t'] == 2),
        'strassen': len(S),
        'adressen': len(adr),
        'adressen_ohne_wohnlage': sum(1 for q in adr if len(q) > 5 and q[5]),
        'adressen_ohne_hauslage': sum(1 for q in adr if len(q) > 5 and q[6]),
        'median_wert_wohnung': statistics.median(z['v'] for z in Z if z['t'] == 1),
        'median_wert_haus': statistics.median(z['v'] for z in Z if z['t'] == 2),
    }
    if getattr(bodenwert_modell, 'bericht', None):
        fs = [q[7] for q in adr if len(q) > 7 and q[5]] , [q[8] for q in adr if len(q) > 7 and q[6]]
        bericht['bodenwert_modell'] = bodenwert_modell.bericht
        for t, f in zip((1, 2), fs):
            f = sorted(f)
            bericht['bodenwert_modell'][t].update({'faktor_p10': f[len(f) // 10], 'faktor_median': f[len(f) // 2], 'faktor_p90': f[len(f) * 9 // 10]})
    dump(os.path.join(aus, 'pruefbericht.json'), bericht, indent=1)
    print(json.dumps(bericht, ensure_ascii=False))


def dump(pfad, daten, indent=None):
    with open(pfad, 'w', encoding='utf-8') as f:
        json.dump(daten, f, ensure_ascii=False, separators=(',', ':') if indent is None else None, indent=indent)


if __name__ == '__main__':
    main()
