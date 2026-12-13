#!/usr/bin/env python3
"""Baut die Nahversorgungs-Daten fuer den Wertbericht.

Eingabe: Ordner mit entpackten Protomaps-Vektorkacheln (Zoom 15, wie bei
build_tiles.py) und strassen.json des Datenstands (Stichprobe fuer die Skala).
Ausgabe: daten/koeln/<stand>/nahversorgung.json
  kat:  {kategorie: [[name, lon, lat, art], ...]}
  q:    {kategorie: 21 Quantile des Rohwerts (0, 5, ..., 100 %)} fuer die Note 1,0-5,0
Daten: (c) OpenStreetMap-Mitwirkende (ODbL), Protomaps.

Aufruf: python3 tools/build_pois.py <kacheln/15> <strassen.json> <ausgabe.json>
"""
import gzip, json, math, os, sys
import mapbox_vector_tile as mvt

KAT = {
    'einkaufen': ['supermarket', 'convenience', 'bakery', 'butcher', 'greengrocer', 'marketplace', 'department_store', 'mall', 'chemist'],
    'bildung': ['kindergarten', 'school', 'university', 'college', 'library', 'music_school'],
    'freizeit': ['playground', 'park', 'sports_centre', 'fitness_centre', 'swimming_pool', 'stadium', 'theatre', 'cinema', 'museum'],
    'gastronomie': ['restaurant', 'cafe', 'pub', 'bar', 'biergarten', 'ice_cream', 'fast_food'],
    'gesundheit': ['doctors', 'pharmacy', 'dentist', 'hospital', 'clinic'],
    'bahn': ['station', 'halt'],
    'stadtbahn': ['tram_stop', 'subway_entrance'],
    'bus': ['bus_stop'],
}
ART = {k: kat for kat, ks in KAT.items() for k in ks}
SKALA = ['einkaufen', 'bildung', 'freizeit', 'gastronomie', 'gesundheit']
BOX = (6.76, 50.82, 7.17, 51.09)


def dist(a, b):
    kx = 111320 * math.cos(math.radians(50.94))
    return math.hypot((a[0] - b[0]) * kx, (a[1] - b[1]) * 110540)


def roh(p, liste):
    return sum(math.exp(-d / 500) for q in liste if (d := dist(p, q[1:3])) < 1500)


def main(kdir, strassen, aus):
    pts = {k: [] for k in KAT}
    for x in os.listdir(kdir):
        for f in os.listdir(os.path.join(kdir, x)):
            y = int(f.split('.')[0]); b = open(os.path.join(kdir, x, f), 'rb').read()
            if b[:2] == b'\x1f\x8b':
                b = gzip.decompress(b)
            L = mvt.decode(b, default_options={'y_coord_down': True}).get('pois')
            if not L:
                continue
            ext = L.get('extent', 4096)
            for ft in L['features']:
                g, pr = ft['geometry'], ft['properties']
                kat = ART.get(pr.get('kind'))
                if not kat or g['type'] != 'Point':
                    continue
                px, py = g['coordinates']; n = 2 ** 15
                lon = (int(x) + px / ext) / n * 360 - 180
                lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * (y + py / ext) / n))))
                if not (BOX[0] <= lon <= BOX[2] and BOX[1] <= lat <= BOX[3]):
                    continue
                pts[kat].append([(pr.get('name') or '').strip(), round(lon, 5), round(lat, 5), pr['kind']])
    # Dubletten (Kachelraender, Haltestellen je Richtung): gleicher Name/Art innerhalb 80 m
    for kat, l in pts.items():
        l.sort(key=lambda p: (p[3], p[0], p[1]))
        rein = []
        for p in l:
            if rein and rein[-1][3] == p[3] and rein[-1][0] == p[0] and dist(rein[-1][1:3], p[1:3]) < (150 if kat in ('bus', 'stadtbahn') else 25):
                continue
            rein.append(p)
        pts[kat] = rein
    st = json.load(open(strassen))
    probe = [[6.7 + s[2] / 1e5, 50.8 + s[3] / 1e5] for s in st[::3]]
    q = {}
    for kat in SKALA:
        w = sorted(roh(p, pts[kat]) for p in probe)
        q[kat] = [round(w[min(len(w) - 1, int(len(w) * i / 20))], 3) for i in range(21)]
    json.dump({'quelle': '© OpenStreetMap-Mitwirkende (ODbL)', 'kat': pts, 'q': q}, open(aus, 'w'), ensure_ascii=False, separators=(',', ':'))
    print({k: len(v) for k, v in pts.items()}, os.path.getsize(aus))


if __name__ == '__main__':
    main(*sys.argv[1:4])
