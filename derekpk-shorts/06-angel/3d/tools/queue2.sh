#!/bin/bash
# queue2.sh : renders the sets named in queue.txt one after the other until queue.txt has the word STOP.
# A line only goes away when the set itself says "nothing to do" = every picture exists. A job that was killed (memory) or failed is started again, at most 4 times, then it goes to failed.txt.
cd /tmp/claude-0/s/249187554767/scratchpad/3d; last=; k=0
while true; do
  n=$(head -1 queue.txt); [ "$n" = STOP ] && exit
  [ -z "$n" ] && { sleep 20; continue; }
  [ "$n" = "$last" ] && k=$((k+1)) || { last=$n; k=1; }
  set -- $n; echo "== $(date -u +%H:%M) $n ($k)"; nice -n 19 ./run.sh $1 r ${2:-all} ${3:-2} 1920 1080 3 2>&1 | grep --line-buffered -E "FRAME|Error|nothing|built" | tee job2.log
  grep -qE "SyntaxError|IndentationError|ImportError|ModuleNotFoundError|NameError" job2.log && { echo "!! mistake in the code, queue stops"; exit 1; }
  if grep -q "nothing to do" job2.log; then :; elif [ $k -lt 5 ]; then sleep 3; continue; else echo "$n" >> failed.txt; echo "!! gave up: $n"; fi
  [ "$(head -1 queue.txt)" = "$n" ] && sed -i 1d queue.txt
done
