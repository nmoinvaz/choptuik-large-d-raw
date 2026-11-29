#!/bin/bash
# #1116 on macm3: the junction test. K35 re-solved in this discretization (Newton, background consistent across x_T),
# then lambda_1, with the horizon element in u (u_L 0.10) and in zeta (U 0.16; on the state's background U 0.14 and 0.18 moved
# lambda_1 by 5e-4 and 1.9e-3). Explicit, 193 points. After chain2e.
{
set -u
until grep -q "N tests done" ~/Source/i1116-work/out/kc55d/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain2e.sh" > /dev/null; do sleep 30; done
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55r; mkdir -p $O
git -C ~/Source/choptuik-i1116 log --oneline -1 > $O/commit.txt
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
rs() {  # tag E uL K extra...
  t=$1; E=$2; uL=$3; K=$4; shift 4
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $t" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 5400 $PY -u ell_coll.py resolve $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 2.2449 \
    --E=$E --P=12 --uL=$uL --K=$K --nev=4 --out=$O/kc55r.jsonl --tag=$t --save=$O/bg_$t.npy "$@" > $O/$t.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $t exit $?" >> $O/series.log
}
rs r_u10_e16 16 0.10 60
rs r_z16_e16 16 0.16 80 --zmap=0.15
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') resolve done" >> $O/series.log
exit
}
