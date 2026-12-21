#!/bin/zsh
# Gap 2 (Lemma F's structural zeros checked in b8m_h8.py and b8m_lc.py): controls, with the code before the fix (OLD).
# Usage, from the main repository's solver/proof: OLD=<dir of the old scripts> gap2.sh   (writes gap2/)
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
HERE=${0:A:h}
OUT=$HERE/gap2
LCC=$HERE/../lc_chain
mkdir -p $OUT
ARC=(--outer=arc --rA=2e-6 --rW=2e-6)
run() { local name=$1; shift; nice -n 10 $PY "$@" > $OUT/$name.out 2>&1; echo "exit $?" >> $OUT/$name.out; echo "$name: $(tail -1 $OUT/$name.out)"; }
{ git rev-parse HEAD; git status --short -- . ; } > $OUT/code.txt
run scan_mut_series_L14 b8m_scan.py 4 14 $ARC --mutate=series
run h8_mut_series_L45 b8m_h8.py 4 45 --log=$LCC/arc45_d0.jsonl $ARC --d0=1e7 --mutate=series
run lc_mut_series_L50 b8m_lc.py 4 50 $ARC --mutate=series
PYTHONPATH=$PWD run old_h8_mut_series_L45 $OLD/b8m_h8.py 4 45 --log=$LCC/arc45_d0.jsonl $ARC --d0=1e7 --mutate=series
PYTHONPATH=$PWD run old_lc_mut_series_L50 $OLD/b8m_lc.py 4 50 $ARC --mutate=series
