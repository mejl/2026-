#!/bin/bash
# popsall.sh : the detector (pops up / vanishes / jumps / pose snaps) over all scenes, one after the other, with little priority and never when memory is short
cd /tmp/claude-0/s/249187554767/scratchpad/3d
for i in $(seq 600); do [ -e t/repl/set_sea.out ] && break; sleep 2; done; cp t/repl/set_sea.out t/pops/set_sea_0b.txt; t/close.sh set_sea; sleep 5
while read -r l; do
  for i in $(seq 60); do [ $(free -m | awk 'NR==2{print $7}') -gt 8000 ] && break; sleep 10; done
  echo "$(date -u +%H:%M) start $l"; nice -n 19 ./v/bin/python t/pops.py $l > t/pops/last.log 2>&1 || { echo "FAILED $l"; tail -3 t/pops/last.log; }
done <<'L'
set_night 0 4575:4791 5152:5423
set_highway 1 4791:4869 4991:5098
set_town 1 5098:5152
set_sea 1 4920:4991
set_forest 1 4869:4920
set_final 0 5423:6290
set_church 0 6290:7487
set_home 0 0:180
set_forest 0 180:1166
set_highway 0 1166:2343
set_town 0 2343:3447
L
echo ALL
