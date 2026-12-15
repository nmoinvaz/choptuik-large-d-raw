#!/bin/bash
F=~/Source/choptuik-large-d-raw/I1287-dh370/fft; cd ~/Source/multidouble-fft || exit 1
P=$(ps -eo pid,nlwp,args | awk '$2>=20 && /python3 hp\/i1274\/rii.py/ {print $1; exit}'); [ -n "$P" ] || { echo "no gamma pid" >> $F/stamps.log; exit 1; }
B=./target/release/examples/dmat_fft
trap 'kill -CONT $P 2>/dev/null' EXIT
echo "--- idle rerun at 8da52643 (t5 m373): gamma rii.py pid $P" >> $F/stamps.log
echo "load before: $(cut -d' ' -f1-3 /proc/loadavg)" >> $F/stamps.log
echo "$(date -u '+%F %T') SIGSTOP $P" >> $F/stamps.log; kill -STOP $P
sleep 10; echo "$(date -u '+%T') load after 10 s: $(cut -d' ' -f1-3 /proc/loadavg)" >> $F/stamps.log
echo "states: $(ps -L -o stat= -p $P | sort | uniq -c | tr '\n' ' ')" >> $F/stamps.log
for t in 1 4 8 1b; do n=${t%b}; s=$(date -u '+%T'); THREADS=$n nice -n 10 $B > $F/idle_threads_$t.txt 2>&1; rc=$?; echo "idle_threads_$t: THREADS=$n start $s end $(date -u '+%T') rc $rc" >> $F/stamps.log; done
kill -CONT $P; echo "$(date -u '+%F %T') SIGCONT $P" >> $F/stamps.log
sleep 5; echo "states after: $(ps -L -o stat= -p $P | sort | uniq -c | tr '\n' ' ') cpu $(ps -o pcpu= -p $P) load $(cut -d' ' -f1-3 /proc/loadavg)" >> $F/stamps.log
echo done >> $F/stamps.log
