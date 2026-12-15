#!/bin/bash
# Shrink the background videos (720p, no audio, web-optimised). Originals kept in /var/backups.
V=/var/www/mensasmoovts.cloud/mts-frontend/corporate-website-design/public/assets/videos
BK=/var/backups/mts-videos-orig; mkdir -p $BK
for f in $V/*.mp4; do
  n=$(basename $f); [ -f $BK/$n ] || cp -a $f $BK/$n
  nice -n 19 ffmpeg -y -loglevel error -threads 1 -i $BK/$n -an -vf "scale=-2:'min(720,ih)'" -c:v libx264 -preset slow -crf 30 -pix_fmt yuv420p -movflags +faststart /tmp/$n || continue
  if [ $(stat -c%s /tmp/$n) -lt $(stat -c%s $BK/$n) ]; then mv /tmp/$n $f; chown mensasmoovts-web: $f; fi
  echo "$n $(du -h $BK/$n | cut -f1) -> $(du -h $f | cut -f1)"
done
echo VIDEOS_DONE
