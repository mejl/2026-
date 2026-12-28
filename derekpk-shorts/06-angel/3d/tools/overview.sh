#!/bin/bash
# overview.sh <set> <tag> <command file> [...]: opens each set, runs the command file, closes it
cd /tmp/claude-0/s/249187554767/scratchpad/3d
while [ $# -ge 3 ]; do
  L=t/repl_ov_$2.log; for i in $(seq 30); do pgrep -f "^./v/bin/python t/repl.py" >/dev/null || break; sleep 1; done; rm -f t/repl/$1.out
  (t/next.sh $L ./v/bin/python t/repl.py $1 0 >/dev/null 2>&1 &); for i in $(seq 400); do grep -q "^look like\|Traceback" $L 2>/dev/null && break; sleep 1; done; cp $3 t/repl/$1.cmd
  for i in $(seq 1800); do [ -e t/repl/$1.out ] && break; pgrep -f "^./v/bin/python t/repl.py $1" >/dev/null || { echo "bench gone"; break; }; sleep 1; done
  head -2 t/repl/$1.out | cut -c1-300; tail -3 t/repl/$1.out | cut -c1-200; ls t/repl/p/*_$2.jpg | wc -l; t/close.sh $1; shift 3
done
