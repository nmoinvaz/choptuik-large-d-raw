#!/bin/bash
# #1116 on macm3 (00:1x UTC, requeued: the u-series is good to u 0.10 only, series_vs_rk): k_c 55 at u_L 0.10 (the horizon element's strength), N_x at each, both states, then
# the pseudospectrum at u_L 0.12. Replaces chain2's remaining runs (u_L 0.08, confounded) and chain2b. Writes
# "diagnostics done" (chain3 waits for it and for no chain2* process).
{
set -u
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55d
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') chain2c, code $(git -C ~/Source/choptuik-i1116 log --oneline -1 | cut -c1-8)" >> $O/series.log
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
dr() {  # tag rec state E uL K
  t=$1; echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $t" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py eig $I/$2 $I/$3 16.0 2.2449 \
    --E=$4 --P=12 --uL=$5 --K=$6 --nev=4 --condensed=1 --out=$O/kc55d.jsonl --tag=$t > $O/$t.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $t exit $?" >> $O/series.log
}
K35="l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy"; ALL="sol_all_D16.0000.map.json sol_all_D16.0000.npy"
dr u10_e48 $K35 48 0.10 60
dr all_u10_e32 $ALL 32 0.10 60
dr all_u10_e48 $ALL 48 0.10 60
dr u10_e64 $K35 64 0.10 60
dr all_u10_e64 $ALL 64 0.10 60
P=~/Source/i1116-work/out/psmin; mkdir -p $P
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start psmin kc55 u10" >> $P/series.log
nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py psmin $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 0,0.4,0.835,2.0,2.2449,2.5 \
  --E=32 --P=12 --uL=0.10 --K=60 --out=$P/psmin.jsonl --tag=kc55_u10_e32 > $P/kc55_u10_e32.log 2>&1
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end psmin kc55 exit $?" >> $P/series.log
nice -n 10 perl -e 'alarm shift; exec @ARGV' 1800 $PY -u ell_coll.py psmin $I/l1kc31r1025.jsonl $I/sol_l1kc31r1025_D10.5000.npy 10.5 0,0.4,0.825080,2.0,2.5,2.873007 \
  --E=24 --P=12 --uL=0.12 --K=50 --out=$P/psmin.jsonl --tag=kc31_e24 > $P/kc31_e24.log 2>&1
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end psmin kc31 exit $?; psmin done" >> $P/series.log
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') diagnostics done" >> $O/series.log
exit
}
