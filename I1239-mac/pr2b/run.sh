#!/bin/bash
# PR 2b loop check: every case, then the controls; each step's exit code in run.out
S=$1
cd ~/Source/choptuik-wt-1239g/hp
PY=~/Source/venv-loop2/bin/python
step() { local name=$1; shift; echo "$(date -u '+%H:%M:%S') start $name: $*" >> $S/run.out; nice -n 10 $PY -u loop_check.py --threads=6 "$@" > $S/$name.log 2>&1; local rc=$?; echo "$(date -u '+%H:%M:%S') $name rc $rc" >> $S/run.out; }
step base
step jvp --cases=f64g,f64gfar --mutate=jvp
step ulp --cases=dd4retry --mutate=ulp
step armijo --cases=stall --mutate=armijo
echo "$(date -u '+%H:%M:%S') all done" >> $S/run.out
