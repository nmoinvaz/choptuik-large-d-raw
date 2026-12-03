#!/bin/bash
# usage: xijob.sh XI... : PLAN_XI.md (1), xi_move.py at T2's X*, D 1000, one radius after another; nice 10
{
O=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5/xi_move
mkdir -p $O
cd /Users/nathan/Source/choptuik-i1154/hp/trackb2 || exit 1
for xi in "$@"; do
  { date -u '+%Y-%m-%d %H:%M start'; echo "xi_move.py at $(git rev-parse --short HEAD): --xi1=$xi"
    nice -n 10 timeout 7200 /Users/nathan/venv-314/bin/python -u xi_move.py --xi1=$xi --out=$O/xi_$xi.json
    echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > $O/xi_$xi.log 2>&1
done
exit
}
