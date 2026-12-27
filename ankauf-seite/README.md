# Startseite und Ankaufsseiten von immocousins.de

Ziel: Immo Cousins soll bei Google und in KI-Suchen als Ankäufer von
Mehrfamilienhäusern in Köln, Hürth und Frechen gefunden werden.

| Datei | Zweck |
|---|---|
| `inhalte.py` | Texte der Ankaufsseiten, eine Seite je Suchabsicht |
| `ratgeber.py` | Texte der Ratgeberseiten (Rechner, Vorlage, Steuer, Milieuschutz) |
| `orte.py`, `zahlen.py`, `daten/` | Seiten für neun Städte, das Umland und die Kölner Stadtteile. Die Zahlen stehen in `daten/` (Zensus 2022, Stadt Köln 31.12.2025) und werden nur gerundet, nie von Hand eingetragen. Keine Einzelseiten je Stadtteil ohne eigene Inhalte. |
| `wissen.py` | Themenplan, KI-Infoseite und Einträge der Entity Map |
| `mieterliste.py` | Baut die Mieterliste als Excel und PDF, nur bei Änderungen nötig |
| `unterlagenliste.py` | Baut die Checkliste der Unterlagen als Excel und PDF, nur bei Änderungen nötig |
| `auswertung.py` | Wertet Exporte der Google Search Console aus, siehe unten |
| `bauen.py` | Baut die Seiten, Seitenübersicht, `sitemap.xml`, `robots.txt`, `llms.txt`, Entity Map und strukturierte Daten |
| `site/` | Genau das, was ausgeliefert wird |
| `site/index.html` | Startseite, wird von Hand gepflegt (Formularfenster kommt von hier) |
| `wrangler.toml` | Live-Worker `immocousins-start`: Startseite und `/start/*` |
| `wrangler.ankauf.toml` | Live-Worker `immocousins-ankauf`: Ankaufsseiten, Sitemap, `robots.txt`, `llms.txt` |
| `vorschau.sh` | Vorschau auf eigener Adresse, für Suchmaschinen gesperrt |

Ändern: Text in `inhalte.py`, `STAND` in `bauen.py` anpassen, `python3 bauen.py`,
Ergebnis ansehen, Vorschau, Freigabe, Deploy.

`bauen.py` bricht ab, wenn zwei Seiten dasselbe Suchwort oder denselben Titel
haben, wenn eine Seite kaum Links aus Texten bekommt, wenn sie in keinem Thema
steht oder wenn ein Beleg der Entity Map nicht mehr wörtlich auf der Seite steht.

## Einmal im Monat: Suchdaten auswerten

In der Search Console unter Leistung die letzten 28 Tage und die 28 Tage davor
als CSV exportieren, dann:

    python3 auswertung.py neu/Suchanfragen.csv alt/Suchanfragen.csv
    python3 auswertung.py neu/Seiten.csv alt/Seiten.csv

Die Ausgabe nennt Einträge auf Platz 4 bis 20 (kleine Verbesserung, großer
Effekt) und solche, die Klicks verlieren (Inhalt auffrischen). Exporte nicht
einchecken.

## Wer liefert was aus?

Vor dem Pages-Projekt `immocousins-rechner` liegen zwei Worker, beide nur mit
Dateien aus `site/`:

- `immocousins-start` liefert `/` und `/start/*`. Seine Routen sind im
  Cloudflare-Dashboard angelegt und stehen bewusst nicht in `wrangler.toml`.
- `immocousins-ankauf` liefert die Pfade aus `wrangler.ankauf.toml`. Eine neue
  Ankaufsseite braucht dort eine Route, wenn kein vorhandenes Muster passt.

Alles andere (`/cashflowrechner/`, `/datenschutz/`, `/api/lead`) kommt weiter von
Pages. Ein Pages-Deploy ändert die Startseite deshalb nicht.

Kommt später eine zweite Sitemap aus dem Pages-Projekt dazu, verdeckt der Worker
sie. Dann hier eine Sitemap-Übersicht anlegen, die beide nennt.

## Live stellen

1. Freigabe einholen.
2. `npx wrangler deploy -c wrangler.ankauf.toml`, direkt danach `npx wrangler deploy`.
3. Prüfen: Startseite (auch mit `/?utm_source=test`), alle Ankaufsseiten,
   `/sitemap.xml`, `/cashflowrechner/` und `/datenschutz/`.
4. IndexNow melden (Schlüsseldatei liegt in `site/`), Sitemap in der Google Search
   Console einreichen.

Zurück zum alten Stand: `npx wrangler rollback <Version> --name immocousins-start`
und, falls auch die Ankaufsseiten weg sollen, `npx wrangler delete --name
immocousins-ankauf`. Stand vor dem 23.12.2026: Version
`7653ace4-eb91-4b22-8942-5737d868aee5`.

## Aktuelles und Investor-Brief

- Beiträge stehen in `aktuelles.py`, neueste oben. `bauen.py` erzeugt daraus `/aktuelles/`, die Beitragsseiten, `feed.xml` und die Seite `/aktuelles/eintragung/` (nicht im Index).
- Jeder Beitrag braucht ein Titelbild (1600 px als `-1600.webp`, dazu `-800.webp`), ein Vorschaubild 1200 × 630 (`og`), Quellen und einen Link aus einem Ratgeber. Fehlt etwas davon, bricht der Bau ab.
- Fotos nur mit geklärten Rechten, Urheber und Lizenz stehen im Bildtext und auf der Kachel. Symbolbilder heißen auch so.
- Eintragung in den Investor-Brief: `site/start/brief.js` sendet an `functions/api/brief.js` (Pages-Projekt), Tabelle in `schema-brief.sql`. Double-Opt-in, Abmeldelink `/aktuelles/eintragung/#ab=<abmeldung>`, Ein-Klick-Abmeldung `POST /api/brief?ab=<abmeldung>`.
- Wird der Einwilligungstext in `bauen.py` geändert, auch `TEXTFASSUNG` in `functions/api/brief.js` anpassen.

Reihenfolge beim Livestellen: Tabelle anlegen (`npx wrangler d1 execute immocousins-leads-eu --remote --file=schema-brief.sql`), Pages (`./deploy.sh` und der dort genannte Befehl), dann `immocousins-start`, zuletzt `immocousins-ankauf`.

## Impressum, Datenschutz und HTTPS

- Texte in `rechtliches.py`, `bauen.py` baut `/impressum/` und `/datenschutz/`. Nach einer Änderung das Datum dort hochsetzen.
- `worker.js` läuft vor beiden Workern: leitet http auf https um und lässt andere Subdomains zum eigenen Projekt durch.
- `_headers` erlaubt nur Skripte aus `/start/`, keine Skripte in der Seite.
