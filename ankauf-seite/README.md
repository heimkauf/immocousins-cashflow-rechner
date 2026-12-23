# Startseite und Ankaufsseiten von immocousins.de

Ziel: Immo Cousins soll bei Google und in KI-Suchen als Ankäufer von
Mehrfamilienhäusern in Köln, Hürth und Frechen gefunden werden.

| Datei | Zweck |
|---|---|
| `inhalte.py` | Texte aller Ankaufsseiten, eine Seite je Suchabsicht |
| `bauen.py` | Baut die Seiten, `sitemap.xml`, `robots.txt`, `llms.txt` und die strukturierten Daten |
| `site/` | Genau das, was ausgeliefert wird |
| `site/index.html` | Startseite, wird von Hand gepflegt (Formularfenster kommt von hier) |
| `wrangler.toml` | Live-Worker `immocousins-start`: Startseite und `/start/*` |
| `wrangler.ankauf.toml` | Live-Worker `immocousins-ankauf`: Ankaufsseiten, Sitemap, `robots.txt`, `llms.txt` |
| `vorschau.sh` | Vorschau auf eigener Adresse, für Suchmaschinen gesperrt |

Ändern: Text in `inhalte.py`, `STAND` in `bauen.py` anpassen, `python3 bauen.py`,
Ergebnis ansehen, Vorschau, Freigabe, Deploy.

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
