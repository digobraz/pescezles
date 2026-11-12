#!/usr/bin/env bash
# pescezles.sk → Cloudflare Worker (static assets). Zdroj = to, čo je v gite (nie neverzované IG/, WEB/, snímky).
# .htaccess sa na Cloudflare nečíta — jeho pravidlá sú v cloudflare/_redirects.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf dist && mkdir dist
git archive HEAD | tar -x -C dist
rm -rf dist/original_html dist/cloudflare dist/.htaccess dist/index.php dist/.gitignore dist/download_images.py dist/wrangler.jsonc
cp cloudflare/_redirects dist/_redirects
echo "dist: $(find dist -type f | wc -l | tr -d ' ') súborov, $(du -sh dist | cut -f1)"
