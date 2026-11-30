#!/bin/bash
# re-render shots after the hair / arm fix; keep each shot's exact frame count
cd "$(dirname "$0")"
LIST="anim3:s05 anim21:s19 anim41:s39 anim2:s04 anim4:s06 anim19:s03 anim6:s08 anim8:s10a anim9:s10b anim11:s12 anim12:s13 anim13:s14 anim14:s15 anim15:s16 anim16:s17 anim20:s18 anim22:s20 anim24:s22 anim25:s23 anim28:s26 anim29:s27 anim33:s31 anim36:s34 anim39:s37 anim40:s38 anim42:s40 anim43:s41 anim47:s45"
for pair in $LIST; do p=${pair%%:*}; s=${pair##*:}
  n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 inter/$s.mp4)
  rm -rf rr_$s; t0=$(date +%s)
  python3 renderanim.py $p.html rr_$s $n > rr_$s.log 2>&1
  got=$(ls rr_$s 2>/dev/null | wc -l)
  if [ "$got" != "$n" ]; then echo "$s FAILED: $got of $n frames ($p)"; tail -3 rr_$s.log; continue; fi
  ffmpeg -loglevel error -y -framerate 24 -i rr_$s/f%04d.png -c:v libx264 -crf 12 -pix_fmt yuv420p inter/$s.new.mp4
  m=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 inter/$s.new.mp4)
  if [ "$m" = "$n" ]; then mv inter/$s.new.mp4 inter/$s.mp4; rm -rf rr_$s rr_$s.log; echo "$s OK ($n frames, $(( $(date +%s)-t0 )) s)"; else echo "$s ENCODE MISMATCH $m vs $n"; fi
done
echo ALL DONE
