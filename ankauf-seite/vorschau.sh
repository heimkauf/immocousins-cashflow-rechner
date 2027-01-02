#!/bin/sh
# Stellt site/ als eigenen Worker auf eine workers.dev-Adresse, gesperrt fuer
# Suchmaschinen. Die Live-Seite bleibt unberuehrt. Formulare senden dort nicht.
set -eu
cd "$(dirname "$0")"
ziel=$(mktemp -d)
trap 'rm -rf "$ziel"' EXIT
cp -R site "$ziel/site"
printf '/*\n  x-robots-tag: noindex, nofollow\n' >> "$ziel/site/_headers"
printf 'User-agent: *\nDisallow: /\n' > "$ziel/site/robots.txt"
cat > "$ziel/wrangler.toml" <<'T'
name = "immocousins-ankauf-vorschau"
compatibility_date = "2026-12-14"
workers_dev = true
preview_urls = false
[assets]
directory = "./site"
html_handling = "auto-trailing-slash"
not_found_handling = "none"
T
npx wrangler deploy --config "$ziel/wrangler.toml"
