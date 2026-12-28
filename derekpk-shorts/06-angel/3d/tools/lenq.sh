#!/bin/bash
# lenq.sh <first> <end> : how long can one 30 MB part be before the eye sees it? Takes a finished busy piece (4-6 s) in nearly perfect quality,
# squeezes it to the bit rate that parts of 30, 45, 60, 75, 90 and 120 seconds would have, and measures how close each stays to the original (SSIM in dB: 1 dB less = first visible softening)
cd /tmp/claude-0/s/249187554767/scratchpad/3d; O=t/lenq/$1_$2; mkdir -p $O; [ -e $O/ref.mp4 ] || ./v/bin/python /home/user/2026-/derekpk-shorts/06-angel/3d/fin.py r $O/ref.mp4 $1 $2 8 | tail -1
for s in 30 45 60 75 90 120; do ( k=$(( 29*8*1000*1048/1000/s - 256 )); for p in 1 2; do ffmpeg -v error -y -i $O/ref.mp4 -an -c:v libx264 -preset slow -threads 1 -b:v ${k}k -maxrate $((k*2))k -bufsize $((k*3))k -pass $p -passlogfile $O/log$s -pix_fmt yuv420p $O/$s.mp4; done
  q=$(ffmpeg -hide_banner -i $O/$s.mp4 -i $O/ref.mp4 -lavfi "[0:v][1:v]ssim" -f null - 2>&1 | grep -o "All:.*"); echo "$s s: $k kbit/s  $q" > $O/$s.txt ) & [ $((s%2)) = 0 ] && [ $s != 30 ] && wait; done; wait; cat $O/30.txt $O/45.txt $O/60.txt $O/75.txt $O/90.txt $O/120.txt
