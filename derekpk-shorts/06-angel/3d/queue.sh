#!/bin/bash
# queue.sh : renders the sets named in queue.txt one after the other (every second picture) until queue.txt has the word STOP.
# A job with an error is tried once more, then it goes to failed.txt; a mistake in the code itself stops the queue (exit 1), the list stays as it is.
cd /tmp/claude-0/s/249187554767/scratchpad/3d; last=
while true; do
  n=$(head -1 queue.txt); [ "$n" = STOP ] && exit
  [ -z "$n" ] && { sleep 20; continue; }
  set -- $n; echo "== $(date -u +%H:%M) $n"; nice -n 19 ./run.sh $1 r ${2:-all} ${3:-2} 1920 1080 3 2>&1 | grep --line-buffered -E "FRAME|Error|nothing|built" | tee job.log
  grep -qE "SyntaxError|IndentationError|ImportError|ModuleNotFoundError|NameError" job.log && { echo "!! mistake in the code, queue stops"; exit 1; }
  grep "Error" job.log | grep -qvE "BrokenPipe|CUEW" && { [ "$last" = "$n" ] || { last=$n; continue; }; echo "$n" >> failed.txt; }
  [ "$(head -1 queue.txt)" = "$n" ] && sed -i 1d queue.txt
done
