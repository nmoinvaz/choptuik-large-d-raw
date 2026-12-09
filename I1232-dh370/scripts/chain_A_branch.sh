#!/bin/bash
# Branch classifier and up march of #1232 Stage A (criteria.md A19): C1b landing at N 48, then from the real solution at D 3.5 up to
# 3.5+0.3i and left at y 0.3, with an N 48 refinement and classification at each checkpoint; stops at the first one that is not BRANCH.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
S=/home/nathan/Source/i1232-raw-stage/I1232-dh370
C=/home/nathan/Source/choptuik-1232/solver/complexd
R="nice -n 10 /home/nathan/Source/venv-1169/bin/python -u -W ignore"
L=$S/logs/A_branch.log
cd /home/nathan/Source/i1232-dh370-work
say() { echo "$@ $(date -u +%T)" >> $L; }
refine() {   # STATE OUTDIR
  mkdir -p $2
  $R $C/refine_c.py $1 48 $2 --dref $($R -c "import numpy as np,sys; print(float(np.load(sys.argv[1])['Delta_ref']))" $1) --maxit 40 >> $L 2>&1
  $R $C/classify.py $2/refine_c.jsonl | tail -1 | tee -a $L
}
say "C1b landing at N 48"
refine $S/march/pts_A_C1ba_N32/D5.000000_+0.000000.npz $S/march/roots_c1b
say "real march 5 -> 3.5"
$R $C/march_path.py $S/inputs/march_N32_real_to5_D5_+0.npz $S/march --tag A_B_real --path 3.5+0i --h_re 0.25 --h0 0.25 --halve_its 8 >> $L 2>&1
rc=$?; say "march exit $rc"; [ $rc = 0 ] || exit 2
refine $S/march/pts_A_B_real/D3.500000_+0.000000.npz $S/march/br_3.5_0 | tee $S/logs/A_branch_cls_3.5_0.txt
grep -q BRANCH $S/logs/A_branch_cls_3.5_0.txt || { say "STOP: the real start at 3.5 is not BRANCH"; exit 3; }
prev=$S/march/pts_A_B_real/D3.500000_+0.000000.npz
i=0
for wp in 3.5+0.3i 3.0+0.3i 2.75+0.3i 2.5+0.3i; do
  re=${wp%%+*}; tag=A_B_y03_$re
  say "march to $wp"
  $R $C/march_path.py $prev $S/march --tag $tag --path $wp --h_re 0.25 --h_im 0.1 --h0 0.1 --halve_its 8 >> $L 2>&1
  rc=$?; say "march exit $rc"; [ $rc = 0 ] || { say "STOP: the march stopped on the leg to $wp"; exit 4; }
  f=$(printf "D%.6f_+0.300000.npz" $re)
  refine $S/march/pts_$tag/$f $S/march/br_${re}_0.3 | tee $S/logs/A_branch_cls_${re}_0.3.txt
  grep -q BRANCH $S/logs/A_branch_cls_${re}_0.3.txt || { say "STOP: the checkpoint $wp is not BRANCH"; exit 5; }
  prev=$S/march/pts_$tag/$f
done
say "ALLDONE four checkpoints BRANCH"
