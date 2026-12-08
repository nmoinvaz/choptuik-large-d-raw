#!/bin/bash
# #1222 Amendment 4e: S7 of the D 300 smoke (S6 failed: its target 1e-34 is below the recurrence's floor, so no judge ran),
# then smoke_1222d_check.py over S1-S4 (stored) and S7. Exit 0 only when every check passes; nothing at D 10000 starts after
# a failure.   smoke_1222d_s7.sh [--mutate rho|step]     (the mutation reruns only the checks)
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
S=$R/smoke_d300_a4
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
IN=/home/nathan/Source/choptuik-large-d-raw-push/I1098-mm5/kfree300/release_ls_h23_D300.0000.npz
COMMON="--kmax 31 --jac_by 25:qq,27:qq --inner nk --target nk --nk_pc= --ddelta 1e-23 --tol_h 1e-7 --outer 1 --inner_chord 0 --joint 1 --nk_long 1 --nk_step_tol 1e-12"
if [ "$1" != --mutate ]; then
  [ -s $S/done_s7.txt ] && { echo "S7 already ran"; exit 4; }
  [ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
  date -u '+%F %T UTC S7 release start' >> $S/order.txt
  echo "code $(git -C $HP rev-parse --short=8 HEAD)" >> $S/order.txt
  $R/smoke_d300/smoke2.sh $HP $S/S7 $IN 25,27 $COMMON --nk_max 25 --nk_true_tol 1e-32 --nk_judge_hexp 70
  date -u '+%F %T UTC S7 checks start' >> $S/order.txt
fi
cd $HP && HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE:$HP nice -n 10 \
  $PY -u $R/smoke_1222d_check.py $S $IN "$@" > $S/check_s7${1:+_mut_$2}.out 2>&1
RC=$?
if [ "$1" != --mutate ]; then
  date -u '+%F %T UTC S7 done' >> $S/order.txt
  echo "rc $RC" > $S/done_s7.txt
fi
cat $S/check_s7${1:+_mut_$2}.out
exit $RC
