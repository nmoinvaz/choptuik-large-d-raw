#!/bin/bash
# #1116 on macm3: does a consistent background stop the N_x drift? K35 re-solved (condensed Newton) at u_L 0.10 on
# 385, 577 and 769 points; on the state's background these give 2.2449473559, 2.2449473299, 2.2449479781. After chain2f.
{
set -u
until grep -q "resolve done" ~/Source/i1116-work/out/kc55r/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain2f.sh" > /dev/null; do sleep 30; done
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55r
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') chain2g, code $(git -C ~/Source/choptuik-i1116 log --oneline -1 | cut -c1-8)" >> $O/series.log
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
rc() {  # tag E
  t=$1; echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $t" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 5400 $PY -u ell_coll.py resolve $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 2.2449 \
    --E=$2 --P=12 --uL=0.10 --K=60 --nev=4 --condensed=1 --out=$O/kc55r.jsonl --tag=$t --save=$O/bg_$t.npy > $O/$t.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $t exit $?" >> $O/series.log
}
rc rc_u10_e32 32
rc rc_u10_e48 48
rc rc_u10_e64 64
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') condensed resolve done" >> $O/series.log
exit
}
