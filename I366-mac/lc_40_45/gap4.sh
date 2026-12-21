#!/bin/zsh
# Gap 4 (b8m_bounds.Geo refuses gamma0 >= 1/2 in arc mode and with the arc region): controls, with the code before the
# fix (OLD). Usage, from the main repository's solver/proof: OLD=<dir of the old scripts> gap4.sh   (writes gap4/)
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
HERE=${0:A:h}
OUT=$HERE/gap4
LCC=$HERE/../lc_chain
mkdir -p $OUT
ARC=(--outer=arc --rA=2e-6 --rW=2e-6)
run() { local name=$1; shift; nice -n 10 $PY "$@" > $OUT/$name.out 2>&1; echo "exit $?" >> $OUT/$name.out; echo "$name: $(tail -1 $OUT/$name.out)"; }
{ git rev-parse HEAD; git status --short -- . ; } > $OUT/code.txt
run scan_gamma05_L14 b8m_scan.py 4 14 $ARC --gamma0=0.5 --log=$OUT/scan_gamma05_L14.jsonl
run h8_gamma05_L45 b8m_h8.py 4 45 --log=$LCC/arc45_d0.jsonl $ARC --d0=1e7 --gamma=0.5
run bounds_gamma05_L14 b8m_bounds.py 4 14 $ARC --gamma0=0.5
PYTHONPATH=$PWD run old_scan_gamma05_L14 $OLD/b8m_scan.py 4 14 $ARC --gamma0=0.5 --log=$OUT/old_scan_gamma05_L14.jsonl
PYTHONPATH=$PWD run old_h8_gamma05_L45 $OLD/b8m_h8.py 4 45 --log=$LCC/arc45_d0.jsonl $ARC --d0=1e7 --gamma=0.5
