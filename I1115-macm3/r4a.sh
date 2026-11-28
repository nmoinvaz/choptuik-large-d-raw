#!/bin/bash
# #1115 R4, part a: refine R0, R1 and K25 with the double-double residual (as R3), one at a time on one thread
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3
PY=$HOME/Source/venv-macm3-1058b/bin/python
SVD=$HOME/Source/I1110-macm3-local/svd_r0.npz
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=1
mkdir -p $R/r4 && cd $W || exit 2
echo "r4a start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $R/r4/r4a_driver.log
for spec in "r0ref l1kc127k070w2.jsonl sol_l1kc127k070w2_D23.0000.npy" "r1ref l1kc127k050m3.jsonl sol_l1kc127k050m3_D23.0000.npy" "k25ref l1kc127k025mm5.jsonl sol_l1kc127k025mm5_D23.0000.npy"; do
  set -- $spec
  echo "start $(date -u '+%F %T')" > $R/r4/refine_$1.log
  nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' 3600 $PY -u ell_eig_refine.py refine $SVD $R/in/$2 $R/in/$3 23 $R/r4/$1.npy --maxit=6 >> $R/r4/refine_$1.log 2>&1
  echo "exit $? $(date -u '+%F %T')" >> $R/r4/refine_$1.log
done
echo "r4a done $(date -u '+%F %T')" >> $R/r4/r4a_driver.log
exit 0
}
