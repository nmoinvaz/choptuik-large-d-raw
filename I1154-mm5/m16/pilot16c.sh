#!/bin/bash
# #1154 (d) pilot on mm5: one evaluation of B2's real rows at M 16, D 1000, xi1 0.10, with the path's step eta 0.075
# (at 0.15 the step matrix turns singular on the arc), from the ladder state truncated to M 16; cap 45 min.
{
W=$HOME/Source/choptuik-i1154; O=$HOME/Source/choptuik-large-d-raw/I1154-mm5/m16; PY=$HOME/venv-314/bin/python
git -C $W fetch -q origin wip/i1154-xi && git -C $W checkout -q --detach 7b5afb6d || exit 2
cd $W/hp/trackb2 || exit 2
{ echo "$(date -u '+%F %H:%M') start; b2_newton.py at $(git -C $W rev-parse --short=8 HEAD)";
  nice -n 10 timeout 2700 $PY -u b2_newton.py --start=$O/start_M16_D1000.json --xi1=0.10 --levels=4 --M=16 --eta=0.075 \
    --pilot --out=$O/pilot_M16_eta075.json;
  echo "exit $?"; echo "$(date -u '+%F %H:%M') end"; } > $O/pilot_M16_eta075.log 2>&1
exit 0
}
