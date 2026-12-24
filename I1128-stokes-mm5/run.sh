#!/bin/sh
# run.sh NAME CAP script args: one thread, lowest priority, killed after CAP; NAME.stdout ends with exit=N (124: cap)
name=$1
cap=$2
shift 2
cd /Users/nathan/Source/choptuik-1128d/solver/factored_s || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUNBUFFERED=1
out=/Users/nathan/Source/out-1128d/$name.stdout
date -u '+start %Y-%m-%d %H:%M:%S' > "$out"
/opt/homebrew/bin/gtimeout "$cap" nice -n 10 /Users/nathan/Source/venv-1128m/bin/python "$@" >> "$out" 2>&1
code=$?
date -u '+end %Y-%m-%d %H:%M:%S' >> "$out"
echo "exit=$code" >> "$out"
