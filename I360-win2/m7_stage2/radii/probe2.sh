#!/bin/bash
# t5, 2026-12-21: #360 stage 2b, M = 7 radii for lemma S (plain, box 1e-6) and the old sector lemma (diag, d 0.2, box 1e-6)
export PATH=/usr/bin:/bin:/mingw64/bin:/c/Users/nathan/Source/venv-i1274/Scripts:$PATH
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
F=D:/choptuik-raw-i1070/I360-win2/m7_stage2/radii
mkdir -p $F; cd C:/Users/nathan/Source/choptuik-i360/solver/proof
job() { out=$1; shift; s=$(date +%s); timeout 1h "$@" > $F/$out 2>&1; echo "$out rc $? $(($(date +%s) - s)) s" >> $F/done.txt; }
export -f job; export F
{ for rp in 0.075 0.07 0.065 0.06; do for k in 10 20 30; do
    echo "S_rp${rp}_k$k.log python lemma6_sector_M.py --M=7 --rp=$rp --k=$k --box=1e-6"; done; done
  for r in 0.08 0.07 0.06 0.055 0.05 0.045; do
    echo "O_r$r.log python fixed_point_M.py --M=7 --diag --sector=0.2 --r0=$r --arg=3pi/8 --box=1e-6"; done
} | xargs -P 12 -L 1 bash -c 'job "$@"' _
