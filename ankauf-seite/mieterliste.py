#!/usr/bin/env python3
"""Baut die Mieterliste (Excel und PDF) für /mieterliste-vorlage/.

Nur nötig, wenn sich die Vorlage ändert. Braucht openpyxl und LibreOffice.
"""
import subprocess
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ZIEL = Path(__file__).resolve().parent / "site" / "mieterliste-vorlage"
ZEILEN = 30
KOPF = 8
SPALTEN = [
    ("Einheit", 15, None), ("Art", 12, None), ("Fläche m²", 9, "#,##0.00"), ("Zimmer", 8, "0.0"),
    ("Mietbeginn", 11, "MM/YYYY"), ("Mietart", 10, None), ("Letzte Erhöhung", 11, "MM/YYYY"),
    ("Kaltmiete € / Monat", 12, "#,##0.00"), ("Kaltmiete € / m²", 10, "#,##0.00"),
    ("Betriebskosten € / Monat", 13, "#,##0.00"), ("Heizkosten € / Monat", 11, "#,##0.00"),
    ("Kaution €", 11, "#,##0.00"), ("Form der Kaution", 13, None), ("Rückstand €", 11, "#,##0.00"),
    ("Mögliche Miete bei Leerstand €", 14, "#,##0.00"), ("Bemerkung", 26, None),
]
TANNE, SAND, LINIE = "12201C", "F4EFE4", "C9C2B2"
rand = Border(*[Side(style="thin", color=LINIE)] * 4)

wb = Workbook()
b = wb.active
b.title = "Mieterliste"
b.sheet_view.showGridLines = False
b["A1"] = "Mieterliste"
b["A1"].font = Font(name="Arial", size=20, bold=True, color=TANNE)
for zeile, (links, rechts) in enumerate((("Objekt, Anschrift", "Stand (Datum)"), ("Baujahr", "Eigentümer")), start=3):
    for spalte, text in (("A", links), ("I", rechts)):
        b[f"{spalte}{zeile}"] = text
        b[f"{spalte}{zeile}"].font = Font(name="Arial", size=10, bold=True)
    for a, z in (("C", "G"), ("K", "N")):
        b.merge_cells(f"{a}{zeile}:{z}{zeile}")
        for c in b[f"{a}{zeile}:{z}{zeile}"][0]:
            c.border = Border(bottom=Side(style="thin", color=TANNE))
            c.font = Font(name="Arial", size=10)
b["K3"].number_format = "DD.MM.YYYY"
b["K3"].alignment = b["C4"].alignment = Alignment(horizontal="left")
b["A6"] = "Bitte die Miete eintragen, die wirklich gezahlt wird. Leere und selbst genutzte Einheiten mit aufführen. Mieternamen erst weitergeben, wenn der Kauf feststeht."
b["A6"].font = Font(name="Arial", size=9, italic=True, color="5B6660")

for i, (titel, breite, _) in enumerate(SPALTEN, start=1):
    c = b.cell(KOPF, i, titel)
    c.font = Font(name="Arial", size=9, bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor=TANNE)
    c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left")
    c.border = rand
    b.column_dimensions[get_column_letter(i)].width = breite
b.row_dimensions[KOPF].height = 40

erste, letzte = KOPF + 1, KOPF + ZEILEN
for z in range(erste, letzte + 1):
    b.row_dimensions[z].height = 17
    for i, (_, _, fmt) in enumerate(SPALTEN, start=1):
        c = b.cell(z, i)
        c.border = rand
        c.font = Font(name="Arial", size=10)
        if fmt:
            c.number_format = fmt
    b.cell(z, 9, f'=IF(AND(N(C{z})>0,N(H{z})>0),H{z}/C{z},"")').fill = PatternFill("solid", fgColor=SAND)

summe = letzte + 1
b.cell(summe, 1, "Summe")
for i in (3, 8, 10, 11, 12, 14, 15):
    s = get_column_letter(i)
    b.cell(summe, i, f"=SUM({s}{erste}:{s}{letzte})").number_format = "#,##0.00;-#,##0.00;"
for i in range(1, len(SPALTEN) + 1):
    c = b.cell(summe, i)
    c.font = Font(name="Arial", size=10, bold=True)
    c.fill = PatternFill("solid", fgColor=SAND)
    c.border = rand

ergebnis = [
    ("Jahreskaltmiete heute", f"=H{summe}*12", '#,##0 "€";-#,##0 "€";'),
    ("Jahreskaltmiete bei Vollvermietung", f"=(H{summe}+O{summe})*12", '#,##0 "€";-#,##0 "€";'),
    ("Durchschnitt je m² vermieteter Fläche", f'=IF(H{summe}>0,H{summe}/SUMIF(H{erste}:H{letzte},">0",C{erste}:C{letzte}),0)', '#,##0.00 "€";-#,##0.00 "€";'),
    ("Einheiten gesamt", f"=COUNTA(A{erste}:A{letzte})", "0;-0;"),
    ("davon leer", f'=COUNTIF(F{erste}:F{letzte},"leer")', "0;-0;"),
]
for n, (titel, formel, fmt) in enumerate(ergebnis, start=summe + 2):
    b.cell(n, 1, titel).font = Font(name="Arial", size=10)
    c = b.cell(n, 5, formel)
    c.font = Font(name="Arial", size=10, bold=True)
    c.number_format = fmt
    c.alignment = Alignment(horizontal="left")
b.cell(summe + 5, 9, "Datum, Unterschrift").font = Font(name="Arial", size=9, color="5B6660")
for i in range(9, 15):
    b.cell(summe + 4, i).border = Border(bottom=Side(style="thin", color=TANNE))
b.cell(summe + 8, 1, "Kostenlose Vorlage von Immo Cousins, immocousins.de/mieterliste-vorlage/").font = Font(name="Arial", size=8, color="5B6660")

for spalte, werte in (("B", "Wohnung,Laden,Büro,Praxis,Gastronomie,Garage,Stellplatz,Sonstiges"),
                      ("F", "normal,Staffel,Index,befristet,selbst genutzt,leer"),
                      ("M", "Konto,bar,Bürgschaft,keine")):
    dv = DataValidation(type="list", formula1=f'"{werte}"', allow_blank=True, showErrorMessage=False)
    dv.add(f"{spalte}{erste}:{spalte}{letzte}")
    b.add_data_validation(dv)
b.conditional_formatting.add(f"A{erste}:P{letzte}", FormulaRule(formula=[f'$F{erste}="leer"'], fill=PatternFill("solid", bgColor="FBE9D7")))
b.freeze_panes = b.cell(erste, 2)
b.page_setup.orientation = "landscape"
b.page_setup.paperSize = b.PAPERSIZE_A4
b.page_setup.fitToWidth = b.page_setup.fitToHeight = 1
b.sheet_properties.pageSetUpPr.fitToPage = True
b.page_margins.left = b.page_margins.right = b.page_margins.top = b.page_margins.bottom = 0.4
wb.properties.title = "Mieterliste Vorlage"
wb.properties.creator = "Immo Cousins"

ZIEL.mkdir(parents=True, exist_ok=True)
datei = ZIEL / "mieterliste-vorlage.xlsx"
wb.save(datei)
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(ZIEL), str(datei)], check=True, stdout=subprocess.DEVNULL)
print("Mieterliste gebaut:", *(f"{p.name} {p.stat().st_size} B" for p in sorted(ZIEL.glob("mieterliste*"))))
