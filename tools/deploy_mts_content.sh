#!/usr/bin/env bash
# Back up, apply content fixes, rebuild and restart the main MTS site.
# Restores the backup automatically if the build or the health check fails.
set -u
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
TS=$(date +%Y%m%d_%H%M%S)
BK=/var/backups/mts-site-$TS
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)

restore() {
  echo "!! $1 - restoring backup from $BK"
  rm -rf "$APP/.next" && cp -a "$BK/.next" "$APP/.next"
  rm -rf "$APP/data" && cp -a "$BK/data" "$APP/data"
  systemctl restart mensasmoovts-web
  sleep 5
  echo "restored; site status: $(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud/)"
  exit 1
}

mkdir -p "$BK" && cp -a "$APP/data" "$BK/data" && cp -a "$APP/.next" "$BK/.next" || { echo "backup failed, nothing changed"; exit 1; }
echo "backup: $BK"

python3 "$SCRIPT_DIR/update_mts_content.py" "$APP/data" || restore "content update failed"
chown -R mensasmoovts-web:mensasmoovts-web "$APP/data"

echo "building (a few minutes)..."
sudo -u mensasmoovts-web bash -lc "cd '$APP' && npm run build" > /tmp/mts-build-$TS.log 2>&1 || { tail -20 /tmp/mts-build-$TS.log; restore "build failed"; }
tail -5 /tmp/mts-build-$TS.log

systemctl restart mensasmoovts-web
sleep 8
for p in / /about /contact; do
  code=$(curl -s -o /dev/null -w '%{http_code}' "https://www.mensasmoovts.cloud$p")
  echo "$code $p"
  [ "$code" = "200" ] || restore "health check failed on $p"
done
echo "DEPLOY-OK"
