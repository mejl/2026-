#!/bin/bash
# deliver.sh in.mp4 out.mp4 : same video, small enough for the chat (about 28 MB)
set -e; T=$(mktemp -d); ffmpeg -loglevel error -y -i "$1" -an -c:v libx264 -preset medium -b:v 4700k -pass 1 -passlogfile "$T/p" -f mp4 /dev/null; ffmpeg -loglevel error -y -i "$1" -c:v libx264 -preset medium -b:v 4700k -maxrate 12000k -bufsize 16000k -pass 2 -passlogfile "$T/p" -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a copy -movflags +faststart "$2"; ls -la "$2" | awk '{print $5/1e6" MB"}'
