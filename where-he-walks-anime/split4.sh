#!/bin/bash
# Chat-sized pieces of the 1080p video, every cut inside an instrumental pause at its quietest frame:
#   1:20.583 (frame 1934, after "...a kingdom from above"), 2:24.500 (frame 3468, after "...to the ends of the earth"),
#   2:55.208 (frame 4205, the instrumental bridge; piece 4 = part 2 of the two-part split).
# Frame-exact video (trim on the concatenated shots), the song trimmed at the same instant. If a piece is over 29.5 MB it is
# re-encoded one CRF step lighter so it can be sent in the chat.
set -eu
D=/tmp/claude-0/-home-user-2026-/5931cad5-a3b8-5fc3-8a5f-fc256652b892/scratchpad/anime2d; cd "$D/inter"
piece(){ local n=$1 a=$2 b=$3 crf=$4; local ta=$(python3 -c "print($a/24)") tb=$(python3 -c "print(($b-$a)/24)")
  ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -ss $ta -t $tb -i ../../mv6/song.m4a -map 0:v -map 1:a \
    -vf "trim=start_frame=$a:end_frame=$b,setpts=PTS-STARTPTS" -c:v libx264 -preset slow -crf $crf -tune animation -pix_fmt yuv420p \
    -c:a aac -b:a 256k -movflags +faststart ../where-he-walks-piece$n.mp4; }
for spec in "1 0 1934" "2 1934 3468" "3 3468 4205"; do set -- $spec; crf=20; piece $1 $2 $3 $crf
  while [ $(stat -c %s ../where-he-walks-piece$1.mp4) -gt 29500000 ] && [ $crf -lt 24 ]; do crf=$((crf+1)); piece $1 $2 $3 $crf; done
  echo "piece $1 crf $crf"; done
cd ..; cp where-he-walks-1080p-part2.mp4 where-he-walks-piece4.mp4
if [ $(stat -c %s where-he-walks-piece4.mp4) -gt 29500000 ]; then cd inter; crf=21; while :; do
    ffmpeg -loglevel error -y -f concat -safe 0 -i list_p2.txt -ss $(python3 -c "print(4205/24)") -i ../../mv6/song.m4a -map 0:v -map 1:a -c:v libx264 -preset slow -crf $crf -tune animation -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart -shortest ../where-he-walks-piece4.mp4
    [ $(stat -c %s ../where-he-walks-piece4.mp4) -le 29500000 ] || [ $crf -ge 24 ] && break; crf=$((crf+1)); done; echo "piece 4 crf $crf"; cd ..; fi
for n in 1 2 3 4; do f=where-he-walks-piece$n.mp4; echo "$f $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $f) frames, $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $f)"; done
