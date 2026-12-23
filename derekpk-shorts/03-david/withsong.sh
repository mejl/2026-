#!/bin/bash
# withsong.sh video.mp4 song.mp4 out.mp4 : mixes in the director's song from exactly 0:38.00 (the song itself is never stored here)
# quieter under the voice, full from the drop, fades out under the end card
set -e; ffmpeg -loglevel error -y -i "$1" -i "$2" -filter_complex "[1:a]atrim=38:84.4,asetpts=PTS-STARTPTS,aresample=48000,volume='if(lt(t,14.9),0.30,if(lt(t,15.8),0.30+0.52*(t-14.9)/0.9,0.82))':eval=frame,afade=t=out:st=44.7:d=1.6[s];[0:a]aresample=48000,volume=1.25[v];[v][s]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.93:level=disabled[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$3"; ls -la "$3" | awk '{print $5/1e6" MB"}'
