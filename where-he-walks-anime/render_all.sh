#!/bin/bash
# Rebuild the "Where He Walks" music video from the sources in this folder.
#
#   bash render_all.sh                 render every shot that is missing or has the wrong frame count, then build the videos
#   bash render_all.sh s16 s13         re-render just these shots (always), then build the videos
#   bash render_all.sh --videos-only   only rebuild the preview / 1080p master / chat pieces from the shot videos in inter/
#
# Needs python3 + playwright (chromium) and ffmpeg. Shot list, page and exact frame count per shot: shots.csv.
# Shots are rendered in 24-frame chunks (PNG -> crf-12 segment -> PNGs deleted) so disk use stays under ~100 MB at a time.
# Outputs (in this folder):
#   inter/<shot>.mp4                  the shot videos (not committed - about 600 MB; rebuild with this script)
#   where-he-walks-anime-so-far.mp4   preview of the whole video, crf 36 (~22 MB)
#   where-he-walks-1080p.mp4          1080p master, crf 20 (~94 MB; GitHub refuses files over 100 MB)
#   where-he-walks-piece1..4.mp4      the 1080p video in four pieces of <= ~29.5 MB (the size the chat accepts), each cut
#                                     inside an instrumental pause at its quietest frame so a join can't clip a sung word:
#                                     1:20.583 (frame 1934), 2:24.500 (frame 3468), 2:55.208 (frame 4205)
set -u
D=$(cd "$(dirname "$0")" && pwd); cd "$D" || exit 1
SONG="$D/audio/song.m4a"; mkdir -p inter
VIDEOS_ONLY=0; ONLY=""
for a in "$@"; do if [ "$a" = "--videos-only" ]; then VIDEOS_ONLY=1; else ONLY="$ONLY $a "; fi; done
count(){ ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$1" 2>/dev/null; }
render_shot(){ local S=$1 P=$2 N=$3 W="rrwork_$1" C=24
  rm -rf "$W"; mkdir "$W"; : > "$W/list.txt"
  for ((a=0; a<N; a+=C)); do local b=$((a+C<N ? a+C : N)); local L; L=$(seq -s, $a $((b-1))); [ $((b-a)) = 1 ] && L="$a,$a"   # one number alone = a frame COUNT
    timeout 1500 python3 renderanim.py "$P.html" "$W/png" "$L" < /dev/null > "$W/log.txt" 2>&1
    ffmpeg -nostdin -loglevel error -y -framerate 24 -start_number $a -i "$W/png/f%04d.png" -frames:v $((b-a)) -c:v libx264 -crf 12 -pix_fmt yuv420p "$W/seg$a.mp4"
    rm -rf "$W/png"; echo "file 'seg$a.mp4'" >> "$W/list.txt"; done
  ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i "$W/list.txt" -c copy "inter/$S.new.mp4"
  local M; M=$(count "inter/$S.new.mp4")
  if [ "$M" = "$N" ]; then mv "inter/$S.new.mp4" "inter/$S.mp4"; echo "$S ok ($N frames)"; else echo "$S FAILED: got $M frames, want $N (see $W/log.txt)"; return 1; fi
  rm -rf "$W"; }
if [ $VIDEOS_ONLY = 0 ]; then
  while IFS=, read -r S P N T DESC; do
    [ "$S" = "shot" ] && continue
    if [ -n "$ONLY" ]; then case "$ONLY" in *" $S "*) ;; *) continue;; esac
    elif [ -f "inter/$S.mp4" ] && [ "$(count inter/$S.mp4)" = "$N" ]; then continue; fi
    echo "rendering $S ($P.html, $N frames)..."; render_shot "$S" "$P" "$N" || exit 1
  done < shots.csv
fi
tail -n +2 shots.csv | cut -d, -f1 | sed "s/.*/file '&.mp4'/" > inter/list.txt
while read -r l; do f=$(echo "$l" | sed -E "s/file '(.*)'/\1/"); [ -f "inter/$f" ] || { echo "missing inter/$f - render it first"; exit 1; }; done < inter/list.txt
ENC="-c:v libx264 -preset slow -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart"
( cd inter && ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i list.txt -i "$SONG" -map 0:v -map 1:a -c:v libx264 -crf 36 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -shortest ../where-he-walks-anime-so-far.mp4 ) && echo "preview: $(count where-he-walks-anime-so-far.mp4) frames (want 6104)"
( cd inter && ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i list.txt -i "$SONG" -map 0:v -map 1:a $ENC -shortest ../where-he-walks-1080p.mp4 ) && echo "1080p master: $(count where-he-walks-1080p.mp4) frames, $(stat -c %s where-he-walks-1080p.mp4) bytes"
piece(){ local n=$1 a=$2 b=$3 crf=$4 ta tb; ta=$(python3 -c "print($a/24)"); tb=$(python3 -c "print(($b-$a)/24)")
  ( cd inter && ffmpeg -nostdin -loglevel error -y -f concat -safe 0 -i list.txt -ss $ta -t $tb -i "$SONG" -map 0:v -map 1:a -vf "trim=start_frame=$a:end_frame=$b,setpts=PTS-STARTPTS" \
      -c:v libx264 -preset slow -crf $crf -tune animation -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart ../where-he-walks-piece$n.mp4 ); }
for spec in "1 0 1934" "2 1934 3468" "3 3468 4205" "4 4205 6104"; do set -- $spec; crf=20; piece $1 $2 $3 $crf
  while [ "$(stat -c %s where-he-walks-piece$1.mp4)" -gt 29500000 ] && [ $crf -lt 24 ]; do crf=$((crf+1)); piece $1 $2 $3 $crf; done
  echo "piece $1: $(count where-he-walks-piece$1.mp4) frames, $(stat -c %s where-he-walks-piece$1.mp4) bytes (crf $crf)"; done
