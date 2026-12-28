#!/bin/bash
# close.sh <set>: ends its bench and waits until it is gone
P=$(pgrep -f "^./v/bin/python t/repl.py $1"); [ -z "$P" ] && { echo "none open"; exit; }; echo QUIT > t/repl/$1.tmp; mv t/repl/$1.tmp t/repl/$1.cmd; for i in $(seq 60); do [ -d /proc/$P ] || break; sleep 1; done; [ -d /proc/$P ] && echo still || echo closed
