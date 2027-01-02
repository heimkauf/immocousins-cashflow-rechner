"""Bestandszahlen für die Ortsseiten.

daten/orte.json: Zensus 2022, Gebäude mit Wohnraum je Gemeinde (Regionaltabelle
Gebäude und Wohnungen, Tabellen CSV-Gebäude und CSV-Wohnungen). mfh = Gebäude
ab 3 Wohnungen, k36 = 3 bis 6, k13 = 13 und mehr, whg = Wohnungen, whg_mfh =
Wohnungen in Gebäuden ab 3 Wohnungen, miete = Nettokaltmiete je m², leq =
Leerstandsquote in Prozent.
"""
import json
from pathlib import Path

ORTE = json.loads((Path(__file__).resolve().parent / "daten" / "orte.json").read_text(encoding="utf-8"))
ZENSUS = '<a href="https://www.zensus2022.de/" rel="noopener" target="_blank">Zensus 2022</a>'
QUELLE = f"""<p class="quelle">Quelle: Statistische Ämter des Bundes und der Länder, {ZENSUS}, Gebäude mit Wohnraum am 15. Mai 2022, eigene Berechnung, gerundet.</p>"""


def punkt(n):
    return f"{int(n):,}".replace(",", ".")


def rund(ort, feld="mfh"):
    """Auf Zehner gerundet, weil der Zensus kleine Zahlen leicht verändert."""
    return punkt(round(ORTE[ort][feld], -1))


def anteil(ort, teil="mfh", ganz="geb"):
    return f"{round(100 * ORTE[ort][teil] / ORTE[ort][ganz])} %"


def miete(ort):
    return f"{ORTE[ort]['miete']:.2f}".replace(".", ",") + "\u00a0€"


def leer(ort):
    return f"{ORTE[ort]['leq']:.1f}".replace(".", ",") + " %"


def bestand(ort):
    """Kleine Tabelle mit den Zahlen des Ortes, Köln daneben zum Vergleich."""
    zeilen = [
        ("Häuser ab 3 Wohnungen", rund(ort), rund("Köln")),
        ("Anteil an allen Wohnhäusern", anteil(ort), anteil("Köln")),
        ("davon mit 3 bis 6 Wohnungen", anteil(ort, "k36", "mfh"), anteil("Köln", "k36", "mfh")),
        ("Wohnungen, die leer stehen", leer(ort), leer("Köln")),
        ("Kaltmiete je m² im Schnitt", miete(ort), miete("Köln")),
    ]
    return (f'<div class="tab"><table>\n<thead><tr><th>Bestand 2022</th><th>{ort}</th><th>Köln</th></tr></thead>\n<tbody>\n'
            + "\n".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in zeilen)
            + f"\n</tbody></table></div>\n{QUELLE}")
