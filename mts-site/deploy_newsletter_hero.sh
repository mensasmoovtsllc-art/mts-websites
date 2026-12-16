#!/bin/bash
set -u
REPO=$1
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
BK=/var/backups/mts-site-$(date +%Y%m%d_%H%M%S)
mkdir -p $BK && cp -a $APP/app $APP/components $APP/data $BK/ && echo "backup $BK"
restore() { echo "RESTORING"; cp -a $BK/app $BK/components $BK/data $APP/; chown -R mensasmoovts-web: $APP/app $APP/components $APP/data; sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" >/dev/null 2>&1; systemctl restart mensasmoovts-web; }
cp $REPO/mts-site/heroes/PageHero.tsx $APP/components/PageHero.tsx
cp $REPO/mts-site/newsletter-page.tsx $APP/app/newsletter/page.tsx
chown -R mensasmoovts-web: $APP/app $APP/components
sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" > /tmp/nl_build.log 2>&1 || { tail -30 /tmp/nl_build.log; restore; exit 1; }
systemctl restart mensasmoovts-web; sleep 6
for p in / /newsletter /contact; do code=$(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud$p); echo "$p $code"; [ "$code" = 200 ] || { restore; exit 1; }; done
echo DEPLOY_OK
