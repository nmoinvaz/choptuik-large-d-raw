#!/bin/bash
# #1115 R2 on macm3: Beyn on the node-11 family of R2 and chord035 (k_c 127, D 23) from #1111 stage 2's block caches
# (9 Chebyshev nodes on [0.094, 0.151], block 12 by ellrs), disc |lam - 0.1225| = 0.025, unlifted and lambda-lifted.
# One thread, each run capped at 2 h.
{
W=$HOME/Source/choptuik-i1115/solver/matter
R=$HOME/Source/choptuik-large-d-raw-i1115/I1115-macm3/r2
C=$HOME/Source/I1111s2-local/c127
PY=$HOME/Source/venv-macm3-1058b/bin/python
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p $R && cd $W || exit 2
echo "r2 start $(date -u '+%F %T') code $(git -C $W rev-parse --short HEAD)" > $R/r2_driver.log
for tag in r2 ch035; do for lf in none lamind; do
  echo "start $(date -u '+%F %T')" > $R/disc_${tag}_${lf}.log
  nice -n 10 caffeinate -i perl -e 'alarm shift @ARGV; exec @ARGV or die "exec"' 7200 $PY -W ignore -u ell_eig.py disc $C $tag 0.094 0.151 9 0.1225 0.025 $R/r2.jsonl --b12=rust --lift=$lf --N=32 --p=16 >> $R/disc_${tag}_${lf}.log 2>&1
  echo "exit $? $(date -u '+%F %T')" >> $R/disc_${tag}_${lf}.log
done; done
echo "r2 done $(date -u '+%F %T')" >> $R/r2_driver.log
exit 0
}
