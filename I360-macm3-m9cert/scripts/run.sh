#!/bin/bash
# usage: run.sh NAME script.py args...   (cwd: the worktree's solver/proof; log: logs/NAME.out)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-360c9/solver/proof || exit 1
LOG=/Users/nathan/Source/out-360c9/logs/$1.out; shift
date -u '+start %Y-%m-%d %H:%M:%S' > "$LOG"
echo "commit: $(git rev-parse --short=10 HEAD)" >> "$LOG"
echo "env: $(env | grep '^CERTIFY' | sort | tr '\n' ' ')" >> "$LOG"
echo "cmd: $*" >> "$LOG"
caffeinate -is nice -n 19 /Users/nathan/Source/venv-360n/bin/python -u "$@" >> "$LOG" 2>&1
rc=$?
echo "exit $rc" >> "$LOG"
date -u '+end %Y-%m-%d %H:%M:%S' >> "$LOG"
exit $rc
