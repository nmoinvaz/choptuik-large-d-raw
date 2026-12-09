#!/bin/bash
# A20 diagnostic: N 48 refinement and classification of the stored N 32 real-axis states of the march 5 -> 3.5 (criteria.md A20).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_branch_diag.log
cd /home/nathan/Source/i1232-dh370-work
for re in 4.500000 4.000000 3.750000 3.625000; do
  st=$S/march/pts_A_B_real/D${re}_+0.000000.npz
  out=$S/march/br_diag_$re; mkdir -p $out
  dref=$($R -c "import numpy as np,sys; print(float(np.load(sys.argv[1])['Delta_ref']))" $st)
  echo "refine $re dref $dref $(date -u +%T)" >> $L
  $R $C/refine_c.py $st 48 $out --dref $dref --maxit 40 >> $L 2>&1
  $R $C/classify.py $out/refine_c.jsonl | tail -1 | tee -a $L
done
echo ALLDONE $(date -u +%T) >> $L
