#!/bin/bash
# the M = 3 zero (5.689112661, 1.653483292) followed to M = 5 as raw I1326-mm5/zeros7/run/s1b.sh does it: a tuned start
# (B5 0.056 B3, C5 0.1 C3), then Newton with the M = 3 Jacobian
. /d/choptuik-gapcount-out/env.sh
cd $SRC
S=$OUT/gap2/follow
N5="--M=5 --max_evals=30 --prec=128 --num_tol=1e-22 --num_n=20 --rho=0.12"
A=5.689112661; w=1.653483292
J=2.070946100510e-21,2.147769203933e-20,-1.037235463146e-20,6.430698982659e-21
echo "== tune M 5 $(date -u +%H:%M:%S)"
$PY third_zero.py tune $N5 --A=$A --w=$w --p=$A,$w,0.431709074365,0.006808642138,0.02417,0.000681 \
    --out=$S/m5start.json --log=$S/m5start.log
echo "exit $?"
echo "== locate M 5 $(date -u +%H:%M:%S)"
$PY third_zero.py locate $N5 --start=$A,$w --from=$S/m5start.json --J=$J --dir=$S/m5loc --iters=20 --cap=0.03 \
    --tol=1e-7 < /dev/null
echo "exit $?"
echo "== done $(date -u +%H:%M:%S)"
