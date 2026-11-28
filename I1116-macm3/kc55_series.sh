#!/bin/bash
# #1116 k_c 55, D 16 (K35 and chord-all) on macm3 (3 BLAS threads, nice 10, 3600 s cap per run)
{
set -u
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55; mkdir -p $O
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
run() {  # tag rec state E P uL K
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $1" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py eig $I/$2 $I/$3 16.0 2.2449 \
    --E=$4 --P=$5 --uL=$6 --K=$7 --nev=6 --out=$O/kc55.jsonl --tag=$1 > $O/$1.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $1 exit $?" >> $O/series.log
}
K35="l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy"; ALL="sol_all_D16.0000.map.json sol_all_D16.0000.npy"
nice -n 10 $PY ell_coll.py check $I/l1kc55k035m.jsonl $I/sol_l1kc55k035m_D16.0000.npy 16.0 --E=16 --P=12 --uL=0.08 --K=50 > $O/check_k35_E16P12.log 2>&1; echo "check exit $?" >> $O/series.log
run k35_e16p12 $K35 16 12 0.08 50
run all_e16p12 $ALL 16 12 0.08 50
run k35_e24p12 $K35 24 12 0.08 50
run all_e24p12 $ALL 24 12 0.08 50
run k35_e32p12 $K35 32 12 0.08 50
run all_e32p12 $ALL 32 12 0.08 50
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') series done" >> $O/series.log
exit
}
