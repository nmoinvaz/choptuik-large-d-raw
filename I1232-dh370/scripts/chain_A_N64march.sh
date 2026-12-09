#!/bin/bash
# A25: N 64 refine at 3.75 from the N 48 state, then the N 64 real march 3.75 -> 3.5, every iterate projected onto the real states.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_N64march.log
cd /home/nathan/Source/i1232-dh370-work
out=$S/march/br64_3.750000; mkdir -p $out
echo "refine N64 3.75 $(date -u +%T)" >> $L
$R $C/refine_c.py $S/march/pts_A_B_real_N48/D3.750000_+0.000000.npz 64 $out --maxit 40 --real 1 >> $L 2>&1
st=$out/refine_c_N64_D3.75_+0.npz
ls $st >> $L 2>&1 || { echo "no state $st" >> $L; exit 1; }
echo "march N64 $(date -u +%T)" >> $L
$R $C/march_path.py $st $S/march --tag A_B_real_N64r --path 3.5+0i --h_re 0.0625 --h0 0.0625 --halve_its 8 --real 1 >> $L 2>&1
echo "ALLDONE exit $? $(date -u +%T)" >> $L
