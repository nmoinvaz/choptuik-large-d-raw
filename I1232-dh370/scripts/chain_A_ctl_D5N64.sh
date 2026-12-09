#!/bin/bash
# A22 controls: N 48 -> 64 refinements at D 5 of the real root and of the A18 landing root, after chain_A_branch_N48real.sh.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_ctl_D5N64.log
cd /home/nathan/Source/i1232-dh370-work
until grep -q ALLDONE $S/logs/A_branch_N48real.log; do sleep 20; done
for pair in real:$S/march/roots_real/refine_c_N48_D5_+0.npz land:$S/march/roots_land40/refine_c_N48_D5_+0.npz; do
  nm=${pair%%:*}; st=${pair#*:}; out=$S/march/ctl64_$nm; mkdir -p $out
  echo "refine N64 $nm $(date -u +%T)" >> $L
  $R $C/refine_c.py $st 64 $out --dref 3.2 --maxit 40 >> $L 2>&1
done
echo ALLDONE $(date -u +%T) >> $L
