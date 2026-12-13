#!/usr/bin/env bash
# Install the LinkedIn-linked Newsletter page on the main MTS site, rebuild and restart.
# Run from the downloaded repo: bash tools/deploy_newsletter.sh
# Restores the backup automatically if the build or the health check fails.
set -u
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
REPO=$(cd "$(dirname "$0")/.." && pwd)
TS=$(date +%Y%m%d_%H%M%S)
BK=/var/backups/mts-site-$TS

restore() {
  echo "!! $1 - restoring backup from $BK"
  rm -rf "$APP/.next" && cp -a "$BK/.next" "$APP/.next"
  rm -rf "$APP/data" && cp -a "$BK/data" "$APP/data"
  cp -a "$BK/newsletter-page.tsx" "$APP/app/newsletter/page.tsx"
  systemctl restart mensasmoovts-web
  sleep 5
  echo "restored; site status: $(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud/)"
  exit 1
}

mkdir -p "$BK" && cp -a "$APP/data" "$BK/data" && cp -a "$APP/.next" "$BK/.next" \
  && cp -a "$APP/app/newsletter/page.tsx" "$BK/newsletter-page.tsx" || { echo "backup failed, nothing changed"; exit 1; }
echo "backup: $BK"

cp "$REPO/mts-site/newsletter-page.tsx" "$APP/app/newsletter/page.tsx" || restore "copy failed"
cp "$REPO/mts-site/linkedinIssues.json" "$APP/data/linkedinIssues.json" || restore "copy failed"
# Remove the template sample posts (invented authors) from the built-in blog data.
python3 - "$APP/data/blogData.json" <<'EOF' || restore "blog data cleanup failed"
import json, sys
p = sys.argv[1]
d = json.load(open(p, encoding="utf-8"))
d["posts"] = []
d["categories"] = []
open(p, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
print("template posts removed")
EOF
python3 "$REPO/tools/fetch_newsletter_covers.py" "$APP" || echo "cover images skipped"
chown mensasmoovts-web:mensasmoovts-web "$APP/app/newsletter/page.tsx" "$APP/data/linkedinIssues.json" "$APP/data/blogData.json"
chown -R mensasmoovts-web:mensasmoovts-web "$APP/public/newsletter-covers" 2>/dev/null

echo "building (a few minutes)..."
sudo -u mensasmoovts-web bash -lc "cd '$APP' && npm run build" > /tmp/mts-build-$TS.log 2>&1 || { tail -25 /tmp/mts-build-$TS.log; restore "build failed"; }
tail -5 /tmp/mts-build-$TS.log

systemctl restart mensasmoovts-web
sleep 8
for p in / /about /newsletter; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "https://www.mensasmoovts.cloud$p")
  echo "$code $p"
  [ "$code" = "200" ] || restore "health check failed on $p"
done
curl -s https://www.mensasmoovts.cloud/newsletter | grep -o -m1 'Subscribe on LinkedIn' && echo "DEPLOY-OK"
