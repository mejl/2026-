#!/bin/bash
# Re-render one shot with exactly the frame count of its current video:  ./rr.sh <page> <shot> [still-frame]
# Renders in chunks of 48 frames (each chunk: PNGs -> a crf-12 segment, PNGs deleted) so a long shot never needs more than ~150 MB
# of disk; the segments are joined without re-encoding. Refuses to swap the new video in unless its frame count matches.
set -u; P=$1; S=$2; K=${3:-}
D=/tmp/claude-0/-home-user-2026-/5931cad5-a3b8-5fc3-8a5f-fc256652b892/scratchpad/anime2d; cd "$D" || exit 1
N=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 inter/$S.mp4)
W="rrwork_$S"; rm -rf "$W"; mkdir "$W"; : > "$W/list.txt"; C=48
for ((a=0; a<N; a+=C)); do b=$((a+C<N ? a+C : N)); L=$(seq -s, $a $((b-1))); [ $((b-a)) = 1 ] && L="$a,$a"   # one number alone would be read as a frame count
  timeout 1500 python3 renderanim.py $P.html "$W/png" "$L" >/dev/null 2>&1
  if [ -n "$K" ] && [ "$K" -ge "$a" ] && [ "$K" -lt "$b" ]; then cp "$W/png/f$(printf %04d $K).png" still_$S.png; fi
  ffmpeg -loglevel error -y -framerate 24 -start_number $a -i "$W/png/f%04d.png" -frames:v $((b-a)) -c:v libx264 -crf 12 -pix_fmt yuv420p "$W/seg$a.mp4"
  rm -rf "$W/png"; echo "file 'seg$a.mp4'" >> "$W/list.txt"; done
ffmpeg -loglevel error -y -f concat -safe 0 -i "$W/list.txt" -c copy inter/$S.new.mp4
M=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 inter/$S.new.mp4)
if [ "$M" = "$N" ]; then v=1; while [ -f inter/$S.v$v.mp4 ]; do v=$((v+1)); done; mv inter/$S.mp4 inter/$S.v$v.mp4; mv inter/$S.new.mp4 inter/$S.mp4; echo "$S ok $N frames (old kept as $S.v$v.mp4)"
else echo "$S MISMATCH new=$M want=$N - not swapped"; rm -f inter/$S.new.mp4; fi
rm -rf "$W"
