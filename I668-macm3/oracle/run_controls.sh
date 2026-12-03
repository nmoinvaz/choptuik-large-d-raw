#!/bin/bash
# #668 step 2: the oracle's controls. Usage: run_controls.sh [MUTATION]  (none = the plain run)
{
CODE=/Users/nathan/Source/choptuik-668/solver/inner_amp
OUT=/Users/nathan/Source/raw-i668-push/I668-macm3/oracle
M=${1:-}
cd "$CODE" || exit 1
if [ -n "$M" ]; then ARG="--mutate=$M"; TAG="_$M"; else ARG=""; TAG=""; fi
timeout 3600 nice -n 10 /Users/nathan/venv-314/bin/python pade_far_floor.py controls "$OUT" --procs=3 $ARG > "$OUT/logs/controls$TAG.log" 2>&1
echo "controls $M exit $?" >> "$OUT/exit_codes.txt"
exit
}
