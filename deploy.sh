#!/bin/sh
# Stellt in dist/ genau die Dateien zusammen, die live gehen sollen.
# Kein Build-Werkzeug - nur Kopieren, damit README, tests.html und dieses
# Skript nicht versehentlich mit auf die Produktivdomain wandern.
#
# Struktur: Der Rechner liegt unter /cashflowrechner/, damit die Wurzel der
# Domain fuer eine spaetere Hauptseite frei bleibt.
set -eu
cd "$(dirname "$0")"
rm -rf dist && mkdir -p dist/cashflowrechner

# Wurzel: Startseite, Fehlerseite und Konfiguration
cp startseite.html dist/index.html
mkdir -p dist/datenschutz && cp datenschutz.html dist/datenschutz/index.html
cp 404.html robots.txt _headers _redirects dist/
for f in immo-cousins-hero.png immo-cousins-hero.webp; do
  [ -f "$f" ] && cp "$f" dist/
done

# Anleitungsvideo und Standbild
mkdir -p dist/cashflowrechner/video
cp video/anleitung.mp4 video/anleitung-standbild.webp dist/cashflowrechner/video/

# Der Rechner selbst
cp index.html dist/cashflowrechner/
for f in immo-cousins-hero.png immo-cousins-hero.webp; do
  [ -f "$f" ] && cp "$f" dist/cashflowrechner/
done

# Preisatlas und Konto (Plattform, Dezember 2026)
for d in preisatlas konto intern ankauf impressum nutzungsbedingungen shared karten daten vendor schrift; do
  cp -R "$d" dist/
done
cp sitemap.xml dist/

# Sicherung: Entwuerfe (Impressum, Nutzungsbedingungen, Datenschutz) gehen nur
# mit ausdruecklicher Freigabe live. Erst nach Anwaltspruefung FREIGABE=1 setzen.
if [ "${FREIGABE:-0}" != "1" ] && grep -rlq -e 'class="entwurf"' -e 'ENTWURF Plattform' -e '2026-12-entwurf' dist; then
  echo "STOPP: dist/ enthaelt Entwuerfe:"; grep -rl -e 'class="entwurf"' -e 'ENTWURF Plattform' -e '2026-12-entwurf' dist | sed 's/^/  /'
  echo "Nur Vorschau-Deploy erlaubt:  npx wrangler pages deploy dist --project-name=immocousins-rechner --branch=vorschau"
  [ "${VORSCHAU:-0}" = "1" ] || exit 1
fi

echo "dist/ bereit:"
find dist -type f -not -path 'dist/karten/*' | sed 's|^dist/|  |' | sort
echo "  karten/: $(find dist/karten -type f | wc -l) Dateien"
echo
echo "Deploy:  npx wrangler pages deploy dist --project-name=immocousins-rechner"
