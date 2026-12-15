#!/bin/bash
# Usage: bash deploy_site.sh REPO_DIR
set -u
REPO=$1
APP=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design
BK=/var/backups/mts-site-$(date +%Y%m%d_%H%M%S)
mkdir -p $BK && cp -a $APP/app $APP/components $APP/data $BK/ && cp -a $APP/.env* $BK/ 2>/dev/null; echo "backup $BK"
restore() { echo "RESTORING"; cp -a $BK/app $BK/components $BK/data $APP/; chown -R mensasmoovts-web: $APP/app $APP/components $APP/data; sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" >/dev/null 2>&1; systemctl restart mensasmoovts-web; }

# Mail: a copy of the existing msmtp config readable by the site user (nothing is printed)
[ -f /etc/msmtprc-mts ] || install -m 600 -o mensasmoovts-web -g mensasmoovts-web /etc/msmtprc /etc/msmtprc-mts
# Contact form recipient: the same mailbox the RAW AERO site already sends from (read on the server)
ADDR=$(sed -n "s/^const FROM_ADDRESS = '\([^']*\)'.*/\1/p" /var/www/rawaero-php/send.php | head -1)
[ -n "$ADDR" ] || { echo "no mailbox found"; exit 1; }
grep -q '^CONTACT_EMAIL=' $APP/.env.local 2>/dev/null || echo "CONTACT_EMAIL=$ADDR" >> $APP/.env.local
chown mensasmoovts-web: $APP/.env.local; chmod 640 $APP/.env.local

python3 $REPO/mts-site/sitefix/update_site.py $APP $REPO || { restore; exit 1; }
chown -R mensasmoovts-web: $APP/app $APP/components $APP/data
sudo -u mensasmoovts-web bash -lc "cd $APP && npm run build" > /tmp/site_build.log 2>&1 || { tail -30 /tmp/site_build.log; restore; exit 1; }
systemctl restart mensasmoovts-web; sleep 6
for p in / /about /innovation /responsibility /newsletter /contact; do
  code=$(curl -s -o /dev/null -w '%{http_code}' https://www.mensasmoovts.cloud$p); echo "$p $code"
  [ "$code" = 200 ] || { restore; exit 1; }
done
printf 'From: MTS Website <%s>\nTo: %s\nSubject: MTS website contact form test\n\nTest message: the contact form on www.mensasmoovts.cloud can now send email.\n' "$ADDR" "$ADDR" | sudo -u mensasmoovts-web /usr/bin/msmtp -C /etc/msmtprc-mts -t -i && echo MAIL_TEST_OK || echo MAIL_TEST_FAILED
echo DEPLOY_OK
