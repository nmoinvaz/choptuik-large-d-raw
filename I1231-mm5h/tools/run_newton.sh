#!/bin/bash
# Newton from a stored tilted state on this machine's h: run_newton.sh STATE OUTDIR  (2 threads, jac f64 as pilot.py, 2 steps)
PYV=$HOME/Source/choptuik-i1231r5/.venv/bin/python
P=$HOME/Source/choptuik-i1231r5/hp/i1153/pilot.py
cd "$(dirname "$0")/.."
exec nice -n 5 "$PYV" "$P" "$1" "$2" --threads 2 --it_max 2 --tag mm5h
