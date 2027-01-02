#!/usr/bin/env python3
"""Baut die Checkliste (Excel und PDF) für /mehrfamilienhaus-verkaufen-unterlagen/.

Nur nötig, wenn sich die Checkliste ändert. Braucht openpyxl und LibreOffice.
"""
import subprocess
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

ZIEL = Path(__file__).resolve().parent / "site" / "mehrfamilienhaus-verkaufen-unterlagen"
TANNE, SAND, LINIE, GRAU = "12201C", "F4EFE4", "C9C2B2", "5B6660"
SPALTEN = [("Unterlage", 36), ("Wofür", 34), ("Wo Sie sie bekommen", 34), ("Wann", 21), ("Stand", 12), ("Bemerkung", 30)]
LISTE = [
    ("Mieterliste", "Mieten, Flächen, Leerstand", "eigene Unterlagen, Verwaltung", "erste Prüfung"),
    ("Grundrisse und Wohnflächen", "Flächen vergleichen", "Bauakte, frühere Kaufunterlagen", "erste Prüfung"),
    ("Fotos von außen, Keller, Dach, Heizung", "Zustand einschätzen", "selbst machen", "erste Prüfung"),
    ("Energieausweis", "Pflicht beim Verkauf", "Aussteller, Energieberatung", "zur Besichtigung"),
    ("Grundbuchauszug", "Eigentum, Schulden, Rechte", "Amtsgericht", "vor dem Angebot"),
    ("Flurkarte", "Grenzen des Grundstücks", "Katasteramt", "vor dem Angebot"),
    ("Auskunft zu Baulasten", "Beschränkungen beim Bauen", "Bauaufsicht", "vor dem Angebot"),
    ("Baugenehmigungen und Pläne", "Genehmigte Wohnungen", "Bauakte", "vor dem Angebot"),
    ("Rechnungen großer Arbeiten", "Alter von Dach, Heizung, Leitungen", "eigene Unterlagen", "vor dem Angebot"),
    ("Wartung und Prüfberichte", "Heizung, Aufzug, Trinkwasser", "Fachbetrieb, Verwaltung", "vor dem Angebot"),
    ("Mietverträge mit Nachträgen", "Der Käufer übernimmt sie", "eigene Unterlagen, Verwaltung", "vor dem Notar"),
    ("Liste der Kautionen", "Übergabe an den Käufer", "Bank, Verwaltung", "vor dem Notar"),
    ("Letzte Betriebskostenabrechnung", "Laufende Kosten", "Verwaltung", "vor dem Notar"),
    ("Verträge: Versicherung, Verwaltung, Dienste", "Laufzeit und Übernahme", "eigene Unterlagen", "vor dem Notar"),
    ("Restschuld und Ablösebetrag", "Löschung der Grundschuld", "Ihre Bank", "vor dem Notar"),
    ("Erbschein oder Testament mit Protokoll", "Nur bei geerbten Häusern", "Nachlassgericht, Notar", "vor dem Notar"),
]
LEER = 4
rand = Border(*[Side(style="thin", color=LINIE)] * 4)
schrift = lambda groesse=10, **mehr: Font(name="Arial", size=groesse, **mehr)

wb = Workbook()
b = wb.active
b.title = "Unterlagen"
b.sheet_view.showGridLines = False
b["A1"] = "Unterlagen für den Verkauf eines Mehrfamilienhauses"
b["A1"].font = schrift(18, bold=True, color=TANNE)
b.row_dimensions[1].height = 28
b["A3"], b["D3"] = "Objekt:", "Stand (Datum):"
for zelle, linie in (("A3", "BC"), ("D3", "EF")):
    b[zelle].font = schrift(bold=True)
    b.merge_cells(f"{linie[0]}3:{linie[1]}3")
    for s in linie:
        b[f"{s}3"].border = Border(bottom=Side(style="thin", color=TANNE))
        b[f"{s}3"].font = schrift()
b["E3"].number_format = "DD.MM.YYYY"
b["E3"].alignment = Alignment(horizontal="left")

KOPF = 5
for i, (titel, breite) in enumerate(SPALTEN, start=1):
    c = b.cell(KOPF, i, titel)
    c.font, c.fill, c.border = schrift(10, bold=True, color="FFFFFF"), PatternFill("solid", fgColor=TANNE), rand
    c.alignment = Alignment(vertical="center", indent=1)
    b.column_dimensions["ABCDEF"[i - 1]].width = breite
b.row_dimensions[KOPF].height = 24
erste, letzte = KOPF + 1, KOPF + len(LISTE) + LEER
for z in range(erste, letzte + 1):
    werte = LISTE[z - erste] if z - erste < len(LISTE) else ()
    b.row_dimensions[z].height = 21
    for i in range(1, len(SPALTEN) + 1):
        c = b.cell(z, i, werte[i - 1] if i <= len(werte) else None)
        c.font, c.border = schrift(bold=i == 1), rand
        c.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
b.row_dimensions[erste + 13].height = 30
b.row_dimensions[erste + 2].height = 30
b.row_dimensions[erste + 15].height = 30

dv = DataValidation(type="list", formula1='"da,bestellt,fehlt,entfällt"', allow_blank=True, showErrorMessage=False)
dv.add(f"E{erste}:E{letzte}")
b.add_data_validation(dv)
for wert, farbe in (("da", "DDEBDD"), ("bestellt", "FFF3D6"), ("fehlt", "FBE0D6")):
    b.conditional_formatting.add(f"E{erste}:E{letzte}", FormulaRule(formula=[f'$E{erste}="{wert}"'], fill=PatternFill("solid", bgColor=farbe)))

fuss = letzte + 2
for n, text in enumerate((
        "Geben Sie Unterlagen zuerst ohne Namen, Telefonnummern und Kontodaten der Mieter weiter.",
        "Diese Liste ersetzt keine Rechtsberatung. Stand: 27. Dezember 2026.",
        "Kostenlose Vorlage von Immo Cousins, immocousins.de/mehrfamilienhaus-verkaufen-unterlagen/")):
    b.cell(fuss + n, 1, text).font = schrift(9, color=GRAU)
b.freeze_panes = b.cell(erste, 2)
b.page_setup.orientation = "landscape"
b.page_setup.paperSize = b.PAPERSIZE_A4
b.page_setup.fitToWidth = b.page_setup.fitToHeight = 1
b.sheet_properties.pageSetUpPr.fitToPage = True
b.page_margins.left = b.page_margins.right = b.page_margins.top = b.page_margins.bottom = 0.45
wb.properties.title = "Unterlagen für den Verkauf eines Mehrfamilienhauses"
wb.properties.creator = "Immo Cousins"

ZIEL.mkdir(parents=True, exist_ok=True)
datei = ZIEL / "unterlagen-hausverkauf.xlsx"
wb.save(datei)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(ZIEL), str(datei)], check=True, stdout=subprocess.DEVNULL)
print("Checkliste gebaut:", *(f"{p.name} {p.stat().st_size} B" for p in sorted(ZIEL.glob("unterlagen*"))))
