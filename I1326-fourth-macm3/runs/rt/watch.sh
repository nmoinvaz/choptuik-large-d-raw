#!/bin/sh
# watch.sh LOG STAGE PID : keep each finished stage's state, and end rtshoot PID when a cut raises |F| two steps running
gtail -n +1 -F --pid="$3" "$1" | awk -v st="$2" -v pid="$3" '
/^  cut [^ ]+ step / {
    cut = $2; it = $4 + 0; match($0, /\|F\| [^,]+/); F = substr($0, RSTART + 4, RLENGTH - 4) + 0
    if (it == 0) { system("cp " st " " st ".before_" cut " 2>/dev/null"); up = 0 } else if (F > prev * 1.01) up++; else up = 0
    prev = F; print; fflush()
    if (up >= 2) { print "STOP: |F| rose two steps"; system("process-arriba kill --pid " pid); exit }
    next
}
/^stage|^rtshoot:/ { print; fflush(); if (/NOT done|^rtshoot:|^stage 1e-10/) exit }
'
