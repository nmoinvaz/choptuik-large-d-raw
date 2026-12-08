#!/bin/bash
# #1222 Amendment 4: D 300 smoke of the GCR's stop on the true residual (S0-S4, S6 of criteria.md). Exit 0 only when every
# check passes (smoke_1222d_check.py); nothing at D 10000 starts after a failure.
#   smoke_1222d.sh [--mutate rho|step]     (the mutation reruns only the checks, on the stored runs)
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
S=$R/smoke_d300_a4
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
IN=/home/nathan/Source/choptuik-large-d-raw-push/I1098-mm5/kfree300/release_ls_h23_D300.0000.npz
COMMON="--kmax 31 --jac_by 25:qq,27:qq --inner nk --target nk --nk_pc= --ddelta 1e-23 --tol_h 1e-7 --outer 1 --inner_chord 0 --joint 1 --nk_long 1 --nk_step_tol 1e-12"
if [ "$1" != --mutate ]; then
  [ -s $S/done.txt ] && { echo "smoke already ran"; exit 4; }
  mkdir -p $S
  date -u '+%F %T UTC release start' > $S/order.txt
  [ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
  echo "code $(git -C $HP rev-parse --short=8 HEAD)" >> $S/order.txt
  $R/smoke_d300/smoke2.sh $HP $S/S1 $IN 25,27 $COMMON --nk_max 2 --nk_save_at 2
  $R/smoke_d300/smoke2.sh $HP $S/S0 $IN 25,27 $COMMON --nk_max 25
  $R/smoke_d300/smoke2.sh $HP $S/S2 $IN 25,27 $COMMON --nk_max 25 --nk_true_tol 1e-26
  $R/smoke_d300/smoke2.sh $HP $S/S4 $IN 25,27 $COMMON --nk_max 25 --nk_true_tol 1e-26 --nk_true_mutate skip
  $R/smoke_d300/smoke2.sh $HP $S/S6 $IN 25,27 $COMMON --nk_max 25 --nk_true_tol 1e-34
  date -u '+%F %T UTC checks start' >> $S/order.txt
fi
cd $HP && HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE:$HP nice -n 10 \
  $PY -u $R/smoke_1222d_check.py $S $IN "$@" > $S/check${1:+_mut_$2}.out 2>&1
RC=$?
if [ "$1" != --mutate ]; then
  date -u '+%F %T UTC done' >> $S/order.txt
  echo "rc $RC" > $S/done.txt
fi
cat $S/check${1:+_mut_$2}.out
exit $RC
