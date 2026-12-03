#!/bin/bash
# #1154 (d) pilot on mm5: one evaluation of B2's real rows at M 16, D 1000, xi1 0.10, from the ladder state truncated to
# M 16 (stored_start.py --M=16), nested levels; then the same at M 8 for the time ratio on the same load.
{
W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/m16; PY=$HOME/venv-314/bin/python
cd $W/hp/trackb2 || exit 2
for M in 16 8; do
  st=$O/start_M16_D1000.json; [ $M = 8 ] && st=$O/../stored/start_M8_D1000.json
  { echo "$(date -u '+%F %H:%M') start; b2_newton.py at $(git -C $W rev-parse --short=8 HEAD)";
    nice -n 10 $PY -u b2_newton.py --start=$st --xi1=0.10 --levels=4 --M=$M --pilot --out=$O/pilot_M$M.json;
    echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/pilot_M$M.log 2>&1
done
exit 0
}
