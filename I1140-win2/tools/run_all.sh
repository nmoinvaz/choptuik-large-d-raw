#!/bin/bash
# run_all.sh: the six hp80 states with the fix (new) and D 1000 with main's profile_s (old, the reproduction control), 4 at a time
S=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/i1140
mkdir -p $S/runs/old $S/runs/new
printf '%s\n' "old D1000" "new D1000" "new D2000" "new D4000" "new D8000" "new D10000" "new D20000s" | xargs -P 4 -L 1 bash $S/run_one.sh
echo ALL_DONE >> $S/runs/new/_exits.txt
