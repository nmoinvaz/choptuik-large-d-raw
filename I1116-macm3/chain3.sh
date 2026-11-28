#!/bin/bash
# #1116 on macm3: the k_c 31 re-solves, after chain2 (diagnostics). Writes the end marker kc31r "series done".
{
set -u
until grep -q "diagnostics done" ~/Source/i1116-work/out/kc55d/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain2" > /dev/null; do sleep 30; done
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc31r
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') chain3, code $(git -C ~/Source/choptuik-i1116 log --oneline -1 | cut -c1-8)" >> $O/series.log
rr() {  # tag E P uL K
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $1" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py resolve $I/l1kc31r1025.jsonl $I/sol_l1kc31r1025_D10.5000.npy 10.5 2.87 \
    --E=$2 --P=$3 --uL=$4 --K=$5 --nev=4 --out=$O/kc31r.jsonl --tag=$1 --save=$O/bg_$1.npy > $O/$1.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $1 exit $?" >> $O/series.log
}
rr r_e16p12b 16 12 0.12 50
rr r_e24p12 24 12 0.12 50
rr r_e24p12u08 24 12 0.08 40
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') series done" >> $O/series.log
exit
}
