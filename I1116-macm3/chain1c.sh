#!/bin/bash
# #1116 on macm3 (22:4x UTC): k_c 55 at higher N_x by the condensed path (less memory), each state at sigma 2.2449
# (lambda_1, with the reduced-problem condition) and sigma 0.4 (the gauge and translation modes), then the k_c 31
# re-solves. Writes the end marker the pilot waits for.
{
set -u
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc55; mkdir -p $O
PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') chain1c, code $(git -C ~/Source/choptuik-i1116 log --oneline -1 | cut -c1-8)" >> $O/series.log
cr() {  # tag rec state E sigma nev
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $1" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' 3600 $PY -u ell_coll.py eig $I/$2 $I/$3 16.0 $5 \
    --E=$4 --P=12 --uL=0.08 --K=50 --nev=$6 --condensed=1 --out=$O/kc55.jsonl --tag=$1 > $O/$1.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $1 exit $?" >> $O/series.log
}
K35="l1kc55k035m.jsonl sol_l1kc55k035m_D16.0000.npy"; ALL="sol_all_D16.0000.map.json sol_all_D16.0000.npy"
cr k35_c32 $K35 32 2.2449 4
cr k35_c48 $K35 48 2.2449 4
cr k35_c64 $K35 64 2.2449 4
cr all_c48 $ALL 48 2.2449 4
cr all_c64 $ALL 64 2.2449 4
cr k35_c48_s04 $K35 48 0.4 8
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') kc55 series done" >> $O/series.log
I=~/Source/i1116-work/in; O=~/Source/i1116-work/out/kc31r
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
