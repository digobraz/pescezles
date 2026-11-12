#!/usr/bin/env bash
# Dokončenie presunu pescezles.sk na Cloudflare (12. 11. 2026):
#  1) web: Worker na trasy pescezles.sk/* a www (A záznamy sú už proxované, DNS sa nemení)
#  2) pošta: zapne Email Routing (MX → Cloudflare → catch-all dogypt@gmail.com)
set -euo pipefail
cd "$(dirname "$0")/.."
ZONE=865ce158a04ac9d2033382117a49b376

echo "== 1) web"
bash cloudflare/build.sh
npx wrangler deploy

echo "== 2) pošta"
T=$(grep '^oauth_token' ~/Library/Preferences/.wrangler/config/default.toml | cut -d'"' -f2)
curl -s -X POST -H "Authorization: Bearer $T" -H "Content-Type: application/json" -d '{}' \
  "https://api.cloudflare.com/client/v4/zones/$ZONE/email/routing/dns" \
  | python3 -c "import json,sys;d=json.load(sys.stdin);print('ok' if d.get('success') else d.get('errors'))"
