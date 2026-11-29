#!/bin/bash
# #1116 on macm3: pseudospectrum checks after chain2 (chain3 waits for this too: its pattern matches chain2b)
{
set -u
until grep -q "diagnostics done" ~/Source/i1116-work/out/kc55d/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain2.sh" > /dev/null; do sleep 30; done
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/psmin; mkdir -p $O
git -C ~/Source/choptuik-i1116 log --oneline -1 > $O/commit.txt
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start kc55" >> $O/series.log
nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py psmin $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 0,0.4,0.835,2.0,2.2449,2.5 \
  --E=48 --P=12 --uL=0.08 --K=50 --out=$O/psmin.jsonl --tag=kc55_c48 > $O/kc55_c48.log 2>&1
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end kc55 exit $?; start kc31" >> $O/series.log
nice -n 10 perl -e 'alarm shift; exec @ARGV' 1800 $PY -u ell_coll.py psmin $I/l1kc31r1025.jsonl $I/sol_l1kc31r1025_D10.5000.npy 10.5 0,0.4,0.825080,2.0,2.5,2.873007 \
  --E=24 --P=12 --uL=0.12 --K=50 --out=$O/psmin.jsonl --tag=kc31_e24 > $O/kc31_e24.log 2>&1
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end kc31 exit $?; psmin done" >> $O/series.log
exit
}
