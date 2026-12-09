#!/bin/bash
# A22 controls at D 5, N 48 -> 64: the real root (iterates projected onto the real states) and the A18 landing root (not projected). Second thread, beside chain_A_branch_N48realP.sh.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_ctl_D5N64b.log
cd /home/nathan/Source/i1232-dh370-work
for pair in land:$S/march/roots_land40/refine_c_N48_D5_+0.npz:0 real:$S/march/roots_real/refine_c_N48_D5_+0.npz:1; do
  nm=${pair%%:*}; rest=${pair#*:}; st=${rest%%:*}; pr=${rest##*:}; out=$S/march/ctl64_$nm; mkdir -p $out
  echo "refine N64 D5 $nm real=$pr $(date -u +%T)" >> $L
  $R $C/refine_c.py $st 64 $out --dref 3.2 --maxit 40 --real $pr >> $L 2>&1
done
echo ALLDONE $(date -u +%T) >> $L
