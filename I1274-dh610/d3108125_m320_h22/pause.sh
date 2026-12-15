#!/bin/bash
# t5's order of 2026-12-15 (hc m360): SIGSTOP the gamma job's rii.py while the 3.0145f pilot runs, by pid.
# rii.py is one process of 49 threads and has no worker processes; the timeout and time wrappers are left running.
F=~/Source/raw-1274/I1274-dh610/d3108125_m320_h22
G=${G:-2755000}
stamp() { echo "$(date -u '+%F %T') $*" >> $F/stamps.log; }
grep -q 'hp/i1274/rii.py' /proc/$G/cmdline 2>/dev/null || { echo "pid $G is not rii.py"; exit 1; }
stamp "PAUSE: pids $(pgrep -af 'hp/i1274/rii.py' | grep -v 'time -v\|timeout' | cut -d' ' -f1 | tr '\n' ' ')(rii.py, $(ls /proc/$G/task | wc -l) threads), SIGSTOP now"
kill -STOP $G; sleep 2
st=$(ps -L -o stat= -p $G | cut -c1 | sort | uniq -c | tr '\n' ' ')
stamp "PAUSE: thread states after SIGSTOP: $st"
