#!/usr/bin/env bash
# Honest Responsibility/Home content + SEO for the main MTS site, and SEO tags for /cyber and /sabastian.
# Backs up first and restores automatically if anything fails.
set -u
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
STATIC=/var/www/static-pages
REPO=$(cd "$(dirname "$0")/.." && pwd)
TS=$(date +%Y%m%d_%H%M%S)
BK=/var/backups/mts-site-$TS

restore() {
  echo "!! $1 - restoring backup from $BK"
  for d in app data public .next; do rm -rf "$APP/$d" && cp -a "$BK/$d" "$APP/$d"; done
  rm -rf "$STATIC" && cp -a "$BK/static-pages" "$STATIC"
  systemctl restart mensasmoovts-web
  sleep 5
  echo "restored; site status: $(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud/)"
  exit 1
}

mkdir -p "$BK" || exit 1
for d in app data public .next; do cp -a "$APP/$d" "$BK/$d" || { echo "backup failed, nothing changed"; exit 1; }; done
cp -a "$STATIC" "$BK/static-pages" || { echo "backup failed, nothing changed"; exit 1; }
echo "backup: $BK"

python3 "$REPO/tools/update_content_seo.py" "$APP" "$REPO" || restore "content/SEO update failed"
chown -R mensasmoovts-web:mensasmoovts-web "$APP/app" "$APP/data" "$APP/public"

# static pages: personal and cyber (HTML + preview images)
for p in sabastian cyber; do cp -a "$REPO/$p/." "$STATIC/$p/" || restore "static copy failed"; done

echo "building (a few minutes)..."
sudo -u mensasmoovts-web bash -lc "cd '$APP' && npm run build" > /tmp/mts-build-$TS.log 2>&1 || { tail -30 /tmp/mts-build-$TS.log; restore "build failed"; }

systemctl restart mensasmoovts-web
sleep 8
for p in / /about /innovation /responsibility /newsletter /contact /robots.txt /sitemap.xml /og-image.png /cyber/ /sabastian/ /cyber/og-image.png /sabastian/og-image.png; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "https://www.mensasmoovts.cloud$p")
  echo "$code $p"
  [ "$code" = "200" ] || restore "health check failed on $p"
done
echo "title: $(curl -s https://www.mensasmoovts.cloud/responsibility | grep -o '<title>[^<]*</title>')"
echo "DEPLOY-OK"
