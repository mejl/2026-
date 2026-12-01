#!/bin/bash
# The 1080p master in two parts, cut at the scene change into shot 36 (2:55.208, frame 4205) - inside the instrumental bridge:
# the last sung word ("...carrying you through") is at 2:50.8 and the singing returns at 3:04.9, so a join can't clip a word.
# Each part is encoded straight from the shot videos (frame-exact at the cut) with the song trimmed at the same sample.
set -eu
D=/tmp/claude-0/-home-user-2026-/5931cad5-a3b8-5fc3-8a5f-fc256652b892/scratchpad/anime2d; cd "$D/inter"
CUTF=4205; CUT=$(python3 -c "print($CUTF/24)")
awk '1; /s35.mp4/{exit}' list.txt > list_p1.txt
awk 'f; /s35.mp4/{f=1}' list.txt > list_p2.txt
head -1 list_p2.txt
ENC="-c:v libx264 -preset slow -crf 20 -tune animation -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart"
ffmpeg -loglevel error -y -f concat -safe 0 -i list_p1.txt -i ../../mv6/song.m4a -map 0:v -map 1:a -frames:v $CUTF -t $CUT $ENC ../where-he-walks-1080p-part1.mp4
ffmpeg -loglevel error -y -f concat -safe 0 -i list_p2.txt -ss $CUT -i ../../mv6/song.m4a -map 0:v -map 1:a $ENC -shortest ../where-he-walks-1080p-part2.mp4
cd ..; for f in where-he-walks-1080p-part1.mp4 where-he-walks-1080p-part2.mp4; do echo "$f $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $f) frames, $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $f)"; done
