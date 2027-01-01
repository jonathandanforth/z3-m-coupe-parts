#!/bin/bash
# r.sh script : runs with a fresh virtual display
for k in 1 2 3 4; do n=$((RANDOM%800+100)); (setsid Xvfb :$n -screen 0 1700x1300x24 -ac >/dev/null 2>&1 & echo $! >work/xv.$n); sleep 2; DISPLAY=:$n v/bin/python "$@"; c=$?; pkill -P $$ Xvfb 2>/dev/null; [ $c = 0 ] && break; done
