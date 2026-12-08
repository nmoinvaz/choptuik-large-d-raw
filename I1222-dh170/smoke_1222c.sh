#!/bin/bash
# #1222 Amendment 3, step 1: D 300 smoke of `release_ls --nk_save_at` and `form_s_nk.py trueres`. Exit 0 only when every
# check passes (S1-S5 in smoke_1222c_check.py); nothing at D 10000 starts after a failure.
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
S=$R/smoke_d300_trueres
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
IN=/home/nathan/Source/choptuik-large-d-raw-push/I1098-mm5/kfree300/release_ls_h23_D300.0000.npz
COMMON="--kmax 31 --jac_by 25:qq,27:qq --inner nk --target nk --nk_pc= --ddelta 1e-23 --tol_h 1e-7 --outer 1 --inner_chord 0 --joint 1"
[ -s $S/done.txt ] && { echo "smoke already ran"; exit 4; }
mkdir -p $S
date -u '+%F %T UTC release start' > $S/order.txt
$R/smoke_d300/smoke2.sh $HP $S/save $IN 25,27 $COMMON --nk_long 1 --nk_max 2 --nk_step_tol 1e-12 --nk_save_at 2
date -u '+%F %T UTC checks start' >> $S/order.txt
cd $HP && HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE:$HP nice -n 10 \
  $PY -u $R/smoke_1222c_check.py $S $IN > $S/check.out 2>&1
RC=$?
date -u '+%F %T UTC done' >> $S/order.txt
echo "rc $RC" > $S/done.txt
cat $S/check.out
exit $RC
