#!/bin/bash
# #1222 Amendment 4: a joint release of h15-23 from D 10000's h13 state with the GCR's stop on the true residual
# (--nk_true_tol 1e-30, the judge a central 2^-140 product), on dh170 (8 threads, nice 10). The step is logged and not
# taken (--nk_long 1); step_final.npz and step_j<k>.npz (the iterate at each judge) go to NAME/.
#   run_1222d.sh NAME PC EST PCSHA8 CENTRAL TMO
#   run_1222d.sh R_At   $R/A_joint/release_ls_h15-23_D10000.0000_pc.npz 8000 d5b4b553 0 10000
#   run_1222d.sh R_seqt $T/release_ls_h17_D10000.0000_pc.npz 11500 893da076 1 14000
# T = ~/Source/choptuik-large-d-raw-push/I1098-dh170/ladder/D10000/tail_a. Refuses to start unless i1231-lift is inactive
# (exit 7) or when the predicted end EST is past the 6 h cap counted from cap_start_a4.txt (exit 6; the file is written
# by the first start). The wall seconds go to NAME/wall.txt.
NAME=${1:?}; PCF=${2:?}; EST=${3:?}; PCSHA=${4:?}; CEN=${5:?}; TMO=${6:?}
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
START=/home/nathan/scratch1222/start/release_ls_h13_D10000.0000.npz
COMMIT=$(git -C $HP rev-parse --short=8 HEAD)
O=$R/$NAME
[ "$(systemctl --user is-active i1231-lift)" = inactive ] || { echo "i1231-lift is not inactive"; exit 7; }
[ -s $R/cap_start_a4.txt ] || date -u +%s > $R/cap_start_a4.txt
[ $(( $(date -u +%s) + EST )) -le $(( $(cat $R/cap_start_a4.txt) + 21600 )) ] || { echo "past the 6 h cap"; exit 6; }
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C ~/Source/choptuik-large-d-raw-push hash-object --no-filters $START)" = d129c179af0632dd98bdcb2a953b3ac55a70c4f0 ] || { echo "start blob differs"; exit 3; }
[ -s $O/wall.txt ] && { echo "$NAME already ran"; exit 4; }
[ "$(sha256sum $PCF | cut -c1-8)" = "$PCSHA" ] || { echo "pc sha256 differs from $PCSHA"; exit 5; }
mkdir -p $O
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
T0=$(date -u +%s)
echo "$NAME start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, code $COMMIT, pc $PCF, central $CEN, est $EST" > $O/run.log
PYTHONPATH=$SITE nice -n 10 timeout $TMO $PY -u form_s.py release_ls $START $O --harm 15,17,19,21,23 --joint 1 --kmax 23 \
  --jac qd --jac_by 15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --nk_pc=$PCF --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads 8 --outer 1 --inner_chord 0 --step_est $EST --nk_long 1 --nk_central $CEN --nk_step_tol 1e-12 \
  --nk_max 25 --nk_cap_s 0 --nk_stall 0 --nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3 --commit $COMMIT > $O/rls.log 2>&1
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $O/wall.txt
echo "$NAME end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, rc $RC" >> $O/run.log
exit $RC
