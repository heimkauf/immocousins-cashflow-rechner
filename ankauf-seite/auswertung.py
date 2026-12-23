#!/usr/bin/env python3
"""Findet Chancen und Verluste in Exporten der Google Search Console.

Aufruf:  python3 auswertung.py NEU.csv [ALT.csv]
Chancen:  Platz 4 bis 20 mit genug Einblendungen.
Verluste: mindestens ein Fünftel weniger Klicks oder drei Plätze schlechter.
"""
import csv
import sys

MINDEST_EINBLENDUNGEN = 10
MINDEST_KLICKS = 5


def zahl(text):
    text = text.replace("%", "").replace("\u00a0", "").strip()
    if "," in text:
        text = text.replace(".", "").replace(",", ".")
    return float(text or 0)


def ganzzahl(text):
    return int("".join(z for z in text if z.isdigit()) or 0)


def lies(pfad):
    with open(pfad, encoding="utf-8-sig", newline="") as datei:
        zeilen = list(csv.reader(datei))
    kopf = [k.strip().lower() for k in zeilen[0]]

    def spalte(*namen):
        for i, k in enumerate(kopf):
            if k in namen:
                return i
        sys.exit(f"{pfad}: Spalte {namen[0]} fehlt, gefunden: {', '.join(zeilen[0])}")

    k, e, p = spalte("klicks", "clicks"), spalte("impressionen", "impressions"), spalte("position")
    return {z[0]: (ganzzahl(z[k]), ganzzahl(z[e]), zahl(z[p])) for z in zeilen[1:] if z}


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    neu = lies(sys.argv[1])
    print("Chancen, Platz 4 bis 20:")
    chancen = [(name, w) for name, w in neu.items() if 4 <= w[2] <= 20 and w[1] >= MINDEST_EINBLENDUNGEN]
    for name, (k, e, p) in sorted(chancen, key=lambda x: -x[1][1]):
        print(f"  Platz {p:4.1f}  {e:6.0f} Einblendungen  {k:4.0f} Klicks  {name}")
    if not chancen:
        print("  keine")
    if len(sys.argv) == 3:
        print("\nVerluste gegenüber dem Zeitraum davor:")
        verluste = []
        for name, (k, e, p) in lies(sys.argv[2]).items():
            nk, ne, np = neu.get(name, (0, 0, 0))
            if (k >= MINDEST_KLICKS and nk <= k * 0.8) or (e >= MINDEST_EINBLENDUNGEN and (ne == 0 or np - p >= 3)):
                verluste.append((k - nk, name, k, nk, p, np))
        for _, name, k, nk, p, np in sorted(verluste, reverse=True):
            print(f"  Klicks {k:.0f} auf {nk:.0f}, Platz {p:.1f} auf {f'{np:.1f}' if np else 'keine Daten'}  {name}")
        if not verluste:
            print("  keine")


if __name__ == "__main__":
    main()
