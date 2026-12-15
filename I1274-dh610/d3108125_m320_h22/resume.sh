#!/bin/bash
# SIGCONT the same pid at once when the pilot's python exits (stop rule, tol reached, call 6 done, or its timeout), then check.
F=~/Source/raw-1274/I1274-dh610/d3108125_m320_h22
G=${G:-2755000}
P=${P:-2724561}
stamp() { echo "$(date -u '+%F %T') $*" >> $F/stamps.log; }
grep -q 'pilot_3841a12a' /proc/$P/cmdline 2>/dev/null || { stamp "RESUME watcher: pid $P is not the pilot, not waiting"; exit 1; }
stamp "RESUME watcher: waits for pilot pid $P to exit, then SIGCONT $G"
while [ -e /proc/$P ] && grep -q 'pilot_3841a12a' /proc/$P/cmdline 2>/dev/null; do sleep 2; done
kill -CONT $G; rc=$?
stamp "RESUME: pilot pid $P exited, SIGCONT $G sent (rc $rc)"
t0=$(awk '{print $14+$15}' /proc/$G/stat); sleep 10; t1=$(awk '{print $14+$15}' /proc/$G/stat)
st=$(ps -L -o stat= -p $G | cut -c1 | sort | uniq -c | tr '\n' ' ')
stamp "RESUME check: thread states $st; CPU $(( (t1 - t0) / 10 )) ticks/s over 10 s (100 ticks/s = one core)"
