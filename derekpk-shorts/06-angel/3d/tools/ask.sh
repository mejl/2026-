#!/bin/bash
# ask.sh <set> [seconds] : sends the text from stdin to the workbench (repl.py) and waits for the answer
cd /tmp/claude-0/s/249187554767/scratchpad/3d; mkdir -p t/repl; [ -e t/repl/$1.out ] && mv t/repl/$1.out t/repl/$1.out.old; cat > t/repl/$1.tmp; mv t/repl/$1.tmp t/repl/$1.cmd
for i in $(seq $((${2:-90}*2))); do [ -e t/repl/$1.out ] && { cat t/repl/$1.out; exit; }; sleep .5; done; echo "not ready yet"
