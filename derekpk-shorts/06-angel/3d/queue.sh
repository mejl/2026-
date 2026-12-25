#!/bin/bash
# queue.sh : renders the sets named in queue.txt one after the other (every second picture), forever, until queue.txt has the word STOP
cd /tmp/claude-0/s/249187554767/scratchpad/3d
while true; do
  n=$(head -1 queue.txt); [ "$n" = STOP ] && exit
  [ -z "$n" ] && { sleep 20; continue; }
  set -- $n; echo "== $(date -u +%H:%M) $n"; nice -n 19 ./run.sh $1 r ${2:-all} ${3:-2} 1280 720 5 2>&1 | grep --line-buffered -E "FRAME|Error|nothing|built"
  [ "$(head -1 queue.txt)" = "$n" ] && sed -i 1d queue.txt
done
