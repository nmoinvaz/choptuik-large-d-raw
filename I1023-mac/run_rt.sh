#!/bin/bash
# One recorded RT re-solve of #1023: bash run_rt.sh WORKTREE NAME [rt_held.py args...]
# Run from the raw folder's checkout root; writes I1023-mac/logs/NAME.log and NAME.exit, appends I1023-mac/runs/runs.jsonl.
WT="$1"; NAME="$2"; shift 2
date -u '+%Y-%m-%d %H:%M:%S start' > "I1023-mac/logs/$NAME.log"
nice -n 10 /Users/nathan/venv-314/bin/python "$WT/solver/rt/rt_held.py" "$@" --tag "$NAME" \
    --out I1023-mac/runs/runs.jsonl --save "I1023-mac/states/$NAME.npz" >> "I1023-mac/logs/$NAME.log" 2>&1
rc=$?
echo $rc > "I1023-mac/logs/$NAME.exit"
date -u '+%Y-%m-%d %H:%M:%S end' >> "I1023-mac/logs/$NAME.log"
exit $rc
