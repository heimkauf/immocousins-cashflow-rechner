# Preisatlas Köln und Nutzerkonto

Konzept: `claude-profil/immocousins-plattform/konzept.md` (Projektdateien). Umsetzung Phase 1a + 1b.
Live nur zusammen, nach Anwaltsprüfung und Freigabe (siehe `SICHERHEIT.md`).

## Adressen

| Pfad | Inhalt |
|---|---|
| `/preisatlas` · `/preis` | Weiterleitung auf `/preisatlas/koeln/` (`/preis` mit `?q=ig` für Reel/ManyChat) |
| `/preisatlas/koeln/` | Karte und Schnell-Check. `#a=Venloer Str. 1`, `#z=<Zone>`, `?s=<geteiltes Ergebnis>` |
| `/preisatlas/methodik/` | So rechnen wir |
| `/ankauf/` | Ankaufsangebot anfragen (`/api/lead`, Quelle `ankauf`) |
| `/konto/…` | Übersicht, anmelden, bestaetigen, neu, immobilie, einstellungen |
| `/api/auth/start`, `/api/auth/verify`, `/api/auth/logout` | Anmeldung per Link oder Code |
| `/api/me`, `/api/me/export` | Konto, Einwilligungen, Export, Löschung |
| `/api/immobilien`, `/api/immobilien/:id` | Immobilien und Schnappschüsse |

## Aufbau

- `shared/wert.js` – ein Rechenmodul für Browser, Functions und Tests. Zahlen in `daten/koeln/2026.1/koeff.json` und `index.json`.
- `shared/suche.js` – Adresssuche im Browser, `strassen.json` + `hausnr/<buchstabe>.json`.
- `preisatlas/atlas.js` – App (aus dem abgenommenen Artefakt vom 12.12.2026).
- `konto/konto.js`, `shared/anmeldung.js`, `shared/verlauf.js` – Konto.
- `server/plattform.js` + `functions/api/…` – Pages Functions, D1-Binding `PDB`.
- `migrations/0001_plattform.sql` – Schema.
- `karten/koeln/v1/` – 2.082 Vektorkacheln (Protomaps/OSM), `karten/schrift/` – Kartenschrift.
- `vendor/maplibre/5.6.0/` – MapLibre CSP-Build, `schrift/dm-sans/` – DM Sans (OFL).

## Daten neu bauen

```
python3 -I tools/build_tiles.py <entpackte-kacheln> karten/koeln/v1
python3 tools/build_pois.py <entpackte-kacheln>/15 daten/koeln/2026.1/strassen.json daten/koeln/2026.1/nahversorgung.json   # Nahversorgung fuer den Wertbericht (braucht mapbox-vector-tile)
python3 -I tools/build_data.py --jahr 2026 --irw <IRW_2026_Polygon> --gebref <koeln.txt> --plz <DE.txt> --brw <BRW_2026_Polygon>
```

Offen: Herkunft des Marktindex (`index.json`) belegen; Stichtagswerte 2022–2025 (Phase 2).

## Tests

```
npm test                                   # Rechenmodul (Gleichheit mit Prototyp, 1.000 Fälle) + Daten
API_BASIS=http://127.0.0.1:8788 node --test tests/api.test.mjs
python3 -I tests/browser.py http://127.0.0.1:8788 /tmp/shots
python3 -I tests/bericht.py http://127.0.0.1:8788 /tmp/bericht   # PDF-Wertbericht, prueft 2 A4-Seiten
```

Lokaler Server: `wrangler.toml` mit `PDB`-Binding und `[vars] ENTWICKLUNG = "1"` in einem Testordner, dann
`npx wrangler d1 migrations apply immocousins-plattform --local` und `npx wrangler pages dev dist --port 8788`.

## Deploy

`sh deploy.sh` stellt `dist/` zusammen und bricht ab, solange Entwürfe enthalten sind.
Vorschau: `VORSCHAU=1 sh deploy.sh && npx wrangler pages deploy dist --project-name=immocousins-rechner --branch=vorschau`.
Produktion erst nach Freigabe: `FREIGABE=1 sh deploy.sh`, Deploy, `./check-live.sh`.


## Verkaufen / Kaufen (Leads)

- Migration `0002_vorhaben.sql`: Vorhaben je Immobilie (`beobachten`, `verkauf_ueberlegt`, `verkauf_geplant`, Zeitraum, Kontakt-Haekchen), Kaufsuche und Telefon je Konto, neue Einwilligungszwecke `kontakt` und `kaufsuche`.
- Konto: Karte "Was hast du mit der Immobilie vor?" auf der Immobilien-Seite, Karte "Du suchst selbst eine Immobilie?" in der Uebersicht, Telefon in den Einstellungen.
- Mit Kontakt-Haekchen geht eine Mail an `MAIL_AN` (Standard verwaltung@heimkauf.de), Antwort-an = Nutzer.
- Interne Liste: `/intern/leads/` (noindex, kein Link von aussen), Daten ueber `GET /api/intern/leads` mit `Authorization: Bearer <ADMIN_TOKEN>`. CSV-Export im Browser.
- Tests: `ADMIN_TOKEN=... API_BASIS=... node --test tests/api.test.mjs`.

## Adressen ohne eigene Lage (ENGINE 1.1)

- `--brw`: Bodenrichtwerte NRW (Shape, opengeodata.nrw.de, dl-de/zero-2-0). Je Adresse ohne eigene Lage ein Lagefaktor `fe`/`fh` (70-130 %), Modell und Leave-one-out-Fehler im Kopf von `tools/build_data.py` und in `pruefbericht.json`.
- `bewerte(z, angaben, K, {entf, lf})`: Faktor, Spanne +4 Punkte +1 je km (max. +12), Genauigkeit gut/mittel/grob (grob ab 1,5 km).
- Migration `0003_lagefaktor.sql`: `properties.lage_faktor`.
- `tools/build_veedel.py --brw <BRW_2026_Polygon>`: 86 Stadtteil-Seiten unter /preisatlas/koeln/<slug>/, Übersicht /preisatlas/koeln/stadtteile/, daten/.../stadtteile.json, Einträge in sitemap.xml. Statisch, ohne Skripte, FAQ- und Breadcrumb-Schema.

## Luftbild und Detailangaben
- `GET /api/immobilien/:id/luftbild[?g=k]`: Luftbild 96 × 60 m um die Immobilie (Digitale Orthophotos NRW, WMS, dl-de/zero-2-0). Nur Eigentümer; Server holt das Bild (nur Koordinaten gehen an den Dienst), Cloudflare-Cache 30 Tage, Browser `private`. Im Konto (Übersicht klein, Detailseite groß) und im Wertbericht (Seite 3).
- Detailangaben (`properties.details_json`, Migration 0004): Außenbereich, Aufzug, Kellerraum (nur Wohnung), Stellplatz, Heizung, Energieklasse, Modernisierungsjahre. Definition in `shared/texte.js` (DETAILS, MODERNISIERT), Prüfung `pruefeDetails`. Fließen nicht in die Schätzung ein, nur in Konto, Bericht und Lead-Mail.
- Foto- und Dokumenten-Upload ("Verkaufsmappe") erst nach dem Start (R2 EU, verschlüsselt, Freigabe durch Nutzer, Anwalt).

## Schnell-Check ohne Konto (Navid 13.12.)
- Ohne Anmeldung zeigt der Atlas den Lagepreis pro m² (typisches Vergleichsobjekt, mit Lagefaktor der Adresse), Spanne, Rang, Miete/m², Preisentwicklung.
- Darunter der Kasten "Was ist deine Wohnung wert?": Eckdaten (Wohnfläche, Baujahr, Zustand, frei/vermietet) sind eintragbar, der eigene Marktwert bleibt verschwommen, bis man sich kostenlos anmeldet ("Wert kostenlos freischalten"). Die Angaben gehen als Vormerkung mit, nach dem Login ist die Immobilie mit Wert gespeichert. Dazu Vorschau des PDF-Berichts (preisatlas/bericht-vorschau.webp) und drei Nutzenpunkte.
- Mit Konto (Hinweis `ic_konto` im sessionStorage) zeigt der Atlas den vollen Rechner. Reine Nutzerführung, keine Zugriffssperre: die Lagedaten sind öffentlich.
- `ziel: 'eingeben'` (Login führt zu /konto/neu/#a=...) bleibt im Server als Alternative erhalten.
