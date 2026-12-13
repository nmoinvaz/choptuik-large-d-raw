#!/bin/bash
# t5's hc of 04:45 UTC 13 Dec: C finishes, then the chain holds before A. The chain's bash (2440765) is stopped (SIGSTOP) so
# it cannot start A; this waits for C's python (2445663), runs the check, kills the stopped bash and stops the unit.
J=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/junk
PY=$HOME/Source/venv-1153/bin/python3
export PYTHONPATH=$HOME/Source/scratch1153/overlay
log() { echo "$(date -u '+%F %T') UTC $*" >> $J/run.out; }
while kill -0 2445663 2>/dev/null; do sleep 15; done
log "C python exited (the chain's bash was stopped, so its own 'C end rc' line is not written)"
$PY -u $J/junk_check.py C $J/C/junkC_D3.0184_M384.jsonl >> $J/run.out 2>&1
log "C check rc $?"
kill -KILL 2440765 2>/dev/null
systemctl --user stop i1153junk2
log "chain held before A: unit i1153junk2 stopped; A and B wait for another machine (t5)"
