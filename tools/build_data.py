#!/usr/bin/env python3
"""Erzeugt die Daten des Preisatlas Koeln fuer einen Jahrgang.

Eingaben (offene Daten, Lizenz dl-de/zero-2-0 bzw. CC BY 4.0):
  --irw      Shapefile der Immobilienrichtwerte (ohne Endung), Stichtag 01.01.<jahr>
  --gebref   Gebaeudereferenzen Koeln als Textdatei (Semikolon, EPSG:25832)
  --plz      GeoNames-Postleitzahlen DE.txt (CC BY 4.0)
Ausgabe: daten/koeln/<jahr>.1/
  zonen.json        Lagen mit Grenzen (GeoJSON, lon/lat)
  zonenwerte.json   dieselben Lagen ohne Grenzen (fuer Functions und Tests)
  orte.json         PLZ-Mittelpunkte
  strassen.json     [name, schluessel, dx, dy, etw, haus, de, dh, bbox]
  hausnr/<s>.json   {strasse: [[nr, dx, dy, etw, haus, (de, dh)], ...]}
  pruefbericht.json Kennzahlen fuer die Sichtpruefung
dx/dy = (lon-6.7)*1e5, (lat-50.8)*1e5; etw/haus = Index der Lage in zonen.json;
de/dh = Entfernung zur naechsten Lage in 100 m, falls die Adresse in keiner liegt.

Aufruf: python3 -I tools/build_data.py --jahr 2026 --irw ... --gebref ... --plz ...
"""
import argparse, collections, json, os, re, statistics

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
        S.setdefault(st, []).append([nr + zus, round((lo - 6.7) * 1e5), round((la - 50.8) * 1e5), e, h]
                                    + ([de, dh] if de or dh else []))
    schreibe_adressen(aus, S)

    plz = {}
    for zeile in open(a.plz, encoding='utf-8'):
        c = zeile.rstrip('\n').split('\t')
        if c[8][:5] == AMTLICHER_SCHLUESSEL_KOELN and c[1].startswith('5'):
            plz.setdefault(c[1], [round(float(c[10]), 5), round(float(c[9]), 5)])
    dump(os.path.join(aus, 'orte.json'), {'plz': plz})
    pruefbericht(aus, Z, S)


def schreibe_adressen(aus, S):
    strassen, dateien = [], collections.defaultdict(dict)
    for st in sorted(S):
        v = sorted(S[st], key=nr_sortierung)
        m = v[len(v) // 2]
        xs = [q[1] for q in v]; ys = [q[2] for q in v]
        k = datei_schluessel(st)
        strassen.append([st, k, m[1], m[2], m[3], m[4], (m[5] if len(m) > 5 else 0), (m[6] if len(m) > 5 else 0),
                         [min(xs), min(ys), max(xs), max(ys)]])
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
    dump(os.path.join(aus, 'pruefbericht.json'), bericht, indent=1)
    print(json.dumps(bericht, ensure_ascii=False))


def dump(pfad, daten, indent=None):
    with open(pfad, 'w', encoding='utf-8') as f:
        json.dump(daten, f, ensure_ascii=False, separators=(',', ':') if indent is None else None, indent=indent)


if __name__ == '__main__':
    main()
