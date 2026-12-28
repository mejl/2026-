#!/bin/bash
# run.sh <set> <args...> : runs a set with the film python; "post" = in-between pictures and repairs (post.sh)
cd /tmp/claude-0/s/249187554767/scratchpad/3d; s=$1; shift; [ "$s" = post ] && exec ./post.sh "$2"; [ "$s" = aside ] && { mkdir -p r_hw27; for f in $(seq $2 $3); do g=$(printf %05d $f).jpg; [ -f r/$g ] && mv r/$g r_hw27/$g; done; echo "nothing to do"; exit; }; exec ./v/bin/python /home/user/2026-/derekpk-shorts/06-angel/3d/$s.py "$@" 2>&1 | grep --line-buffered -E "FRAME|built|rror|File|line [0-9]|nothing"
