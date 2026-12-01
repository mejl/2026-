#!/bin/bash
# re-render one shot with exactly the frame count of its current video: ./rr.sh <page> <shot> [still-frame]
set -u; P=$1; S=$2; K=${3:-}
N=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 inter/$S.mp4)
rm -rf tr_$S && timeout 1500 python3 renderanim.py $P.html tr_$S $N >/dev/null 2>&1
ffmpeg -loglevel error -y -framerate 24 -i tr_$S/f%04d.png -c:v libx264 -crf 12 -pix_fmt yuv420p inter/$S.new.mp4
M=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 inter/$S.new.mp4)
if [ "$M" = "$N" ]; then v=1; while [ -f inter/$S.v$v.mp4 ]; do v=$((v+1)); done; cp inter/$S.mp4 inter/$S.v$v.mp4; mv inter/$S.new.mp4 inter/$S.mp4; echo "$S ok $N frames (old kept as $S.v$v.mp4)"; [ -n "$K" ] && cp tr_$S/f$(printf %04d $K).png still_$S.png
else echo "$S MISMATCH new=$M want=$N - not swapped"; rm -f inter/$S.new.mp4; fi
rm -rf tr_$S
