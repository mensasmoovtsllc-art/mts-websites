#!/bin/bash
# Usage: bash deploy_innovation.sh REPO_DIR
set -u
REPO=$1
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
BK=/var/backups/mts-site-$(date +%Y%m%d_%H%M%S)
mkdir -p $BK && cp -a $APP/app $APP/components $APP/data $BK/ && echo "backup $BK"
restore() { echo "RESTORING"; rm -f $APP/components/InnovationHero.tsx; cp -a $BK/app $BK/components $BK/data $APP/; chown -R mensasmoovts-web: $APP/app $APP/components $APP/data; sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" >/dev/null 2>&1; systemctl restart mensasmoovts-web; }
python3 $REPO/mts-site/innovation/update_innovation.py $APP $REPO || { restore; exit 1; }
chown -R mensasmoovts-web: $APP/app $APP/components $APP/data
sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" > /tmp/innov_build.log 2>&1 || { tail -30 /tmp/innov_build.log; restore; exit 1; }
systemctl restart mensasmoovts-web; sleep 6
code=$(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud/innovation)
echo "innovation $code"; [ "$code" = 200 ] || { restore; exit 1; }
echo DEPLOY_OK
