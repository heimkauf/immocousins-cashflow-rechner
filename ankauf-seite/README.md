# Startseite und Ankaufsseiten von immocousins.de

Ziel: Immo Cousins soll bei Google und in KI-Suchen als Ankäufer von
Mehrfamilienhäusern in Köln, Hürth und Frechen gefunden werden.

| Datei | Zweck |
|---|---|
| `inhalte.py` | Texte aller Ankaufsseiten, eine Seite je Suchabsicht |
| `bauen.py` | Baut die Seiten, `sitemap.xml`, `robots.txt`, `llms.txt` und die strukturierten Daten |
| `site/` | Genau das, was ausgeliefert wird |
| `site/index.html` | Startseite, wird von Hand gepflegt (Formularfenster kommt von hier) |
| `wrangler.toml` | Live-Worker `immocousins-start` mit Routen |
| `vorschau.sh` | Vorschau auf eigener Adresse, für Suchmaschinen gesperrt |

Ändern: Text in `inhalte.py`, `STAND` in `bauen.py` anpassen, `python3 bauen.py`,
Ergebnis ansehen, Vorschau, Freigabe, Deploy.

## Wer liefert was aus?

Vor dem Pages-Projekt `immocousins-rechner` liegt der Worker `immocousins-start`.
Er liefert nur die Pfade aus `wrangler.toml`. Alles andere (`/cashflowrechner/`,
`/datenschutz/`, `/api/lead`) kommt weiter von Pages. Ein Pages-Deploy ändert die
Startseite deshalb nicht.

Kommt später eine zweite Sitemap aus dem Pages-Projekt dazu, verdeckt der Worker
sie. Dann hier eine Sitemap-Übersicht anlegen, die beide nennt.

## Live stellen

1. Freigabe einholen.
2. Routen in `wrangler.toml` mit dem Cloudflare-Dashboard vergleichen.
3. `npx wrangler deploy` in diesem Ordner.
4. Prüfen: Startseite, alle Ankaufsseiten, `/sitemap.xml`, `/cashflowrechner/`,
   `/datenschutz/` und eine Testanfrage.
5. IndexNow melden (Schlüsseldatei liegt in `site/`), Sitemap in der Google Search
   Console einreichen.

Zurück zum alten Stand: `npx wrangler rollback`. Neue Routen bleiben dabei
bestehen und müssen im Dashboard entfernt werden.
