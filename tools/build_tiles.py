#!/usr/bin/env python3
"""Baut die Kartenkacheln fuer den Preisatlas als Einzeldateien.

Eingabe: ein Ordner mit entpackten Vektorkacheln {z}/{x}/{y}.pbf
(Protomaps-Basiskarte, Ausschnitt Koeln, z. B. mit
`pmtiles extract https://build.protomaps.com/<datum>.pmtiles koeln.pmtiles
 --bbox=6.76,50.82,7.17,51.09 --maxzoom=15` und anschliessend entpackt).

Ausgabe: karten/koeln/v1/{z}/{x}/{y}.pbf.gz (gzip, nur Zoom 10-15),
ohne die Ebenen 'pois' und 'boundaries', die die Karte nicht zeigt.
Daten: (c) OpenStreetMap-Mitwirkende (ODbL), Protomaps.

Aufruf: python3 -I tools/build_tiles.py <eingabe> <ausgabe>
"""
import gzip, os, sys

DROP = {'pois', 'boundaries'}


def varint(b, i):
    r = s = 0
    while True:
        c = b[i]; i += 1; r |= (c & 0x7f) << s; s += 7
        if c < 0x80:
            return r, i


def enc(v):
    o = bytearray()
    while True:
        x = v & 0x7f; v >>= 7
        if v:
            o.append(x | 0x80)
        else:
            o.append(x); return bytes(o)


def ebenen(b):
    i = 0
    while i < len(b):
        tag, i = varint(b, i)
        if tag != (3 << 3 | 2):
            raise ValueError('unerwartetes Feld in Kachel')
        laenge, j = varint(b, i)
        koerper = b[j:j + laenge]
        _, k = varint(koerper, 0)
        n, k2 = varint(koerper, k)
        yield koerper[k2:k2 + n].decode(), b[i:j + laenge]
        i = j + laenge


def main(ein, aus):
    anzahl = groesse = 0
    for z in sorted(os.listdir(ein), key=int):
        if int(z) < 10:
            continue
        for x in os.listdir(os.path.join(ein, z)):
            for f in os.listdir(os.path.join(ein, z, x)):
                if not f.endswith('.pbf'):
                    continue
                b = open(os.path.join(ein, z, x, f), 'rb').read()
                rest = bytearray()
                for name, teil in ebenen(b):
                    if name not in DROP:
                        rest += enc(3 << 3 | 2) + teil
                ziel = os.path.join(aus, z, x)
                os.makedirs(ziel, exist_ok=True)
                gz = gzip.compress(bytes(rest), 9, mtime=0)
                open(os.path.join(ziel, f + '.gz'), 'wb').write(gz)
                anzahl += 1; groesse += len(gz)
    print(f'{anzahl} Kacheln, {groesse / 2**20:.1f} MiB')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
