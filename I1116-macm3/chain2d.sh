#!/bin/bash
# #1116 on macm3: the zeta-mapped horizon element at k_c 55 (K35, then both states at U 0.18), after chain2c.
# chain3 waits for this too (its pattern i1116-work/chain2 matches).
{
set -u
until grep -q "diagnostics done" ~/Source/i1116-work/out/kc55d/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain2c.sh" > /dev/null; do sleep 30; done
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55z; mkdir -p $O
git -C ~/Source/choptuik-i1116 log --oneline -1 > $O/commit.txt
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
zr() {  # tag rec state E U K
  t=$1; echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $t" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py eig $I/$2 $I/$3 16.0 2.2449 \
    --E=$4 --P=12 --uL=$5 --K=$6 --zmap=0.15 --nev=4 --condensed=1 --out=$O/kc55z.jsonl --tag=$t > $O/$t.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $t exit $?" >> $O/series.log
}
K35="l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy"; ALL="sol_all_D16.0000.map.json sol_all_D16.0000.npy"
zr z10_e32 $K35 32 0.10 60
zr z14_e32 $K35 32 0.14 80
zr z18_e32 $K35 32 0.18 110
zr z22_e32 $K35 32 0.22 150
zr z18_e48 $K35 48 0.18 110
zr all_z18_e48 $ALL 48 0.18 110
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') zeta done" >> $O/series.log
exit
}
