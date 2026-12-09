#!/bin/bash
# A23: the real branch at N 48 from D 3.75 down to 3.5 with every Newton iterate projected onto the real states, then N 64 refinements (projected) at 4.0 and 3.5
# and the D 5 controls (real root projected, landing root not).
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_branch_N48realP.log
cd /home/nathan/Source/i1232-dh370-work
dref() { $R -c "import numpy as np,sys; print(float(np.load(sys.argv[1])['Delta_ref']))" $1; }
echo "march N48 real projected 3.75 -> 3.5 $(date -u +%T)" >> $L
$R $C/march_path.py $S/march/pts_A_B_real_N48/D3.750000_+0.000000.npz $S/march --tag A_B_real_N48r --path 3.5+0i --h_re 0.125 --h0 0.0625 --halve_its 8 --real 1 >> $L 2>&1
echo "march exit $? $(date -u +%T)" >> $L
for re in 4.000000 3.500000; do
  st=$(ls $S/march/pts_A_B_real_N48r/D${re}_+0.000000.npz $S/march/pts_A_B_real_N48/D${re}_+0.000000.npz 2>/dev/null | head -1)
  [ -n "$st" ] || { echo "no state $re" >> $L; continue; }
  out=$S/march/br64_$re; mkdir -p $out
  echo "refine N64 $re $(date -u +%T)" >> $L
  $R $C/refine_c.py $st 64 $out --dref $(dref $st) --maxit 40 --real 1 >> $L 2>&1
done
for pair in real:$S/march/roots_real/refine_c_N48_D5_+0.npz:1 land:$S/march/roots_land40/refine_c_N48_D5_+0.npz:0; do
  nm=${pair%%:*}; rest=${pair#*:}; st=${rest%%:*}; pr=${rest##*:}; out=$S/march/ctl64_$nm; mkdir -p $out
  echo "refine N64 D5 $nm real=$pr $(date -u +%T)" >> $L
  $R $C/refine_c.py $st 64 $out --dref 3.2 --maxit 40 --real $pr >> $L 2>&1
done
echo ALLDONE $(date -u +%T) >> $L
