#!/bin/bash
# post.sh set:shots:first:end  -> in-between pictures, finds the torn ones, renders those for real
cd /tmp/claude-0/s/249187554767/scratchpad/3d; IFS=: read -r s k a b <<< "$1"; P=/home/user/2026-/derekpk-shorts/06-angel/3d
echo "built tweens $1"; ./v/bin/python $P/fin.py r x $a $b --only 2>&1 | grep -E "missing|Error" | tail -3; echo "built $(./v/bin/python $P/hard.py r $a $b | head -1)"
[ -s r_tw/hard.txt ] && { cp r_tw/hard.txt r_tw/hard_$a.txt; ./run.sh $s r $k @r_tw/hard_$a.txt 1920 1080 3; }
