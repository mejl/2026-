#!/bin/bash
# waits until no other test is running, then does its own: one test at a time beside the queue. next.sh <log> <command...>
log=$1; shift; exec 9>t/test.lock; flock 9; while pgrep -f "t/ray.py|run.sh set_highway thw1" >/dev/null; do sleep 2; done; "$@" > $log 2>&1; echo "TEST OVER $log $?"
