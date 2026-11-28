#!/bin/bash
# #1116 on macm3: k_c 55 convergence diagnostics on K35 (condensed), after chain1c. Ends with a marker in kc55d.
{
set -u
while pgrep -f "i1116-work/chain1c" > /dev/null; do sleep 30; done
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55d; mkdir -p $O
git -C ~/Source/choptuik-i1116 log --oneline -1 > $O/commit.txt
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
K35="l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy"
dr() {  # tag E P uL K extra...
  t=$1; E=$2; P=$3; uL=$4; K=$5; shift 5
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $t" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py eig $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 2.2449 \
    --E=$E --P=$P --uL=$uL --K=$K --nev=4 --condensed=1 --out=$O/kc55d.jsonl --tag=$t "$@" > $O/$t.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $t exit $?" >> $O/series.log
}
dr d_u06 32 12 0.06 40
dr d_u10 32 12 0.10 60
dr d_p16 24 16 0.08 50
dr d_ref 32 12 0.08 50 --refine0=0.3:0.6
dr d_p16e36 36 16 0.08 50
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') diagnostics done" >> $O/series.log
exit
}
