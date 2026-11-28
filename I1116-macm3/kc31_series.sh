#!/bin/bash
# #1116 k_c 31, D 10.5 convergence series on macm3 (3 BLAS threads, nice 10, 1800 s cap per run)
{
set -u
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc31; mkdir -p $O
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
run() {  # tag E P uL K
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $1" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 1800 $PY ell_coll.py eig $I/l1kc31r1025.jsonl $I/sol_l1kc31r1025_D10.5000.npy 10.5 2.87 \
    --E=$2 --P=$3 --uL=$4 --K=$5 --nev=6 --out=$O/kc31.jsonl --tag=$1 > $O/$1.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $1 exit $?" >> $O/series.log
}
nice -n 10 $PY ell_coll.py check $I/l1kc31r1025.jsonl $I/sol_l1kc31r1025_D10.5000.npy 10.5 --E=16 --P=12 --uL=0.12 --K=50 > $O/check_E16P12.log 2>&1; echo "check exit $?" >> $O/series.log
run e08p10 8 10 0.12 50
run e12p12 12 12 0.12 50
run e16p12 16 12 0.12 50
run e24p12 24 12 0.12 50
run e32p12 32 12 0.12 50
run e24p16 24 16 0.12 50
run e24p12u08 24 12 0.08 40
run e24p12u16 24 12 0.16 70
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') series done" >> $O/series.log
exit
}
