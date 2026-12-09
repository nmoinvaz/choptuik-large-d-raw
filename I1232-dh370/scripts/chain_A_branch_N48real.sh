#!/bin/bash
# A21 calibration: the real branch at N 48 from D 5 down to 3.5, N 48 -> 64 refinement and classification at 4.0 and 3.5.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_branch_N48real.log
cd /home/nathan/Source/i1232-dh370-work
echo "march N48 real 5 -> 3.5 $(date -u +%T)" >> $L
$R $C/march_path.py $S/march/roots_real/refine_c_N48_D5_+0.npz $S/march --tag A_B_real_N48 --path 3.5+0i --h_re 0.25 --h0 0.25 --halve_its 8 >> $L 2>&1
echo "march exit $? $(date -u +%T)" >> $L
for re in 4.000000 3.500000; do
  st=$S/march/pts_A_B_real_N48/D${re}_+0.000000.npz
  [ -f $st ] || { echo "no state $re" >> $L; continue; }
  out=$S/march/br64_$re; mkdir -p $out
  dref=$($R -c "import numpy as np,sys; print(float(np.load(sys.argv[1])['Delta_ref']))" $st)
  echo "refine N64 $re dref $dref $(date -u +%T)" >> $L
  $R $C/refine_c.py $st 64 $out --dref $dref --maxit 40 >> $L 2>&1
  $R $C/classify.py $out/refine_c.jsonl | tail -1 | tee -a $L
done
echo ALLDONE $(date -u +%T) >> $L
