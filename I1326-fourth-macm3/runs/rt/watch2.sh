#!/bin/sh
# watch2.sh LOG STAGE PID : keep each cut's starting state, and end rtshoot PID when |F| rises two steps running or a
# stage ends with |F| above 1e-20 (no lowering then)
gtail -n +1 -F --pid="$3" "$1" | awk -v st="$2" -v pid="$3" '
function stop(why) { print "STOP: " why; system("process-arriba kill --pid " pid); exit }
/^  cut [^ ]+ step / {
    cut = $2; it = $4 + 0; match($0, /\|F\| [^,]+/); F = substr($0, RSTART + 4, RLENGTH - 4) + 0
    if (it == 0) { system("cp " st " " st ".before_" cut " 2>/dev/null"); up = 0 } else if (F > prev * 1.01) up++; else up = 0
    prev = F; print; fflush()
    if (up >= 2) stop("|F| rose two steps")
    next
}
/^stage/ {
    print; fflush()
    if (/NOT done/) exit
    match($0, /\|F\| [^;]+/); F = substr($0, RSTART + 4, RLENGTH - 4) + 0
    if (F > 1e-20) stop("stage ended with |F| " F " above 1e-20")
}
/^SOLVED|^NOT SOLVED|^rtshoot:/ { print; exit }
'
