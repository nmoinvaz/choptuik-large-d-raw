#!/bin/bash
# One recorded RT re-solve of #1023's three-grid test: bash grids/run_rt.sh WORKTREE NAME [rt_held.py args...]
# Run from the raw checkout's root; writes I1023-mac/grids/logs/NAME.log and NAME.exit, appends grids/runs/runs.jsonl,
# saves grids/states/NAME.npz.
WT="$1"; NAME="$2"; shift 2
G=I1023-mac/grids
date -u '+%Y-%m-%d %H:%M:%S start' > "$G/logs/$NAME.log"
nice -n 10 /Users/nathan/venv-314/bin/python "$WT/solver/rt/rt_held.py" "$@" --tag "$NAME" \
    --out $G/runs/runs.jsonl --save "$G/states/$NAME.npz" >> "$G/logs/$NAME.log" 2>&1
rc=$?
echo $rc > "$G/logs/$NAME.exit"
date -u '+%Y-%m-%d %H:%M:%S end' >> "$G/logs/$NAME.log"
exit $rc
