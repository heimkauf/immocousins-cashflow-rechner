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
# Rechtsseiten kommen fertig aus ankauf-seite/bauen.py (Quelle: rechtliches.py)
for s in impressum datenschutz; do
  mkdir -p "dist/$s" && cp "ankauf-seite/site/$s/index.html" "dist/$s/"
done
cp 404.html robots.txt _redirects dist/

# Skripte stehen im Rechner direkt in der Seite. Statt 'unsafe-inline' erlaubt
# die CSP nur genau diese Skripte, jedes ueber seinen Fingerabdruck.
node -e '
  const { readFileSync, writeFileSync } = require("fs");
  const { createHash } = require("crypto");
  const skripte = [...readFileSync("index.html", "utf8").matchAll(/<script>([\s\S]*?)<\/script>/g)];
  if (!skripte.length) throw new Error("Keine Skripte in index.html gefunden");
  const summen = skripte.map((m) => `\u0027sha256-${createHash("sha256").update(m[1]).digest("base64")}\u0027`);
  writeFileSync("dist/_headers", readFileSync("_headers", "utf8").replace("@@SKRIPTE@@", summen.join(" ")));
'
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

echo "dist/ bereit:"
find dist -type f | sed 's|^dist/|  |' | sort
echo
echo "Deploy:  npx wrangler pages deploy dist --project-name=immocousins-rechner"
