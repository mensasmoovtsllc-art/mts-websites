#!/bin/bash
set -u
REPO=$1
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
BK=/var/backups/mts-site-$(date +%Y%m%d_%H%M%S)
mkdir -p $BK && cp -a $APP/app $APP/components $APP/data $BK/ && echo "backup $BK"
restore() { echo "RESTORING"; cp -a $BK/app $BK/components $BK/data $APP/; chown -R mensasmoovts-web: $APP/app $APP/components $APP/data; sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" >/dev/null 2>&1; systemctl restart mensasmoovts-web; }
python3 $REPO/mts-site/about/update_about.py $APP || { restore; exit 1; }
chown -R mensasmoovts-web: $APP/app $APP/components $APP/data
sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" > /tmp/about_build.log 2>&1 || { tail -30 /tmp/about_build.log; restore; exit 1; }
systemctl restart mensasmoovts-web; sleep 6
for p in / /about; do code=$(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud$p); echo "$p $code"; [ "$code" = 200 ] || { restore; exit 1; }; done
rm -rf /var/www/static-pages/cyber/src-a9t4q
echo DEPLOY_OK
