#!/bin/bash
# #1222 Amendment 2: the joint release of h15-23 from D 10000's h13 state with the target step's GCR run past its usual stop
# (--nk_long 1: update test off, one `product` record per product, the step logged and not taken), on dh170 (8 threads, nice 10).
#   run_1222b.sh NAME PC MAX CAP STALL EST [PCSHA8]
#   run_1222b.sh S_settled $R/A_joint/release_ls_h15-23_D10000.0000_pc.npz 60 5400 15 5900 d5b4b553
#   run_1222b.sh K_h13pc auto 5 0 0 1350 35ca1dc3
# PC: a saved preconditioner's path, or "auto" for the one beside the start state (h13's, as run C). PCSHA8: the first 8
# digits of the sha256 the file must have. The wall seconds of the python process go to NAME/wall.txt.
NAME=${1:?}; PC=${2:?}; MAXP=${3:?}; CAP=${4:?}; STALL=${5:?}; EST=${6:?}; PCSHA=$7
R=/home/nathan/Source/choptuik-large-d-raw/I1222-dh170
HP=/home/nathan/Source/choptuik-1222/hp; SITE=/home/nathan/Source/site_A170
PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
START=/home/nathan/scratch1222/start/release_ls_h13_D10000.0000.npz
COMMIT=$(git -C $HP rev-parse --short=8 HEAD)
O=$R/$NAME; mkdir -p $O
PCF=$PC; [ "$PC" = auto ] && PCF=${START%.npz}_pc.npz
[ "$(git -C $HP status --short -- form_s.py form_s_nk.py | wc -l)" = 0 ] || { echo "HP is dirty"; exit 2; }
[ "$(git -C ~/Source/choptuik-large-d-raw-push hash-object --no-filters $START)" = d129c179af0632dd98bdcb2a953b3ac55a70c4f0 ] || { echo "start blob differs"; exit 3; }
[ -s $O/wall.txt ] && { echo "$NAME already ran"; exit 4; }
[ -z "$PCSHA" ] || [ "$(sha256sum $PCF | cut -c1-8)" = "$PCSHA" ] || { echo "pc sha256 differs from $PCSHA"; exit 5; }
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
T0=$(date -u +%s)
echo "$NAME start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, code $COMMIT, pc $PCF, max $MAXP, cap $CAP s, stall $STALL" > $O/run.log
PYTHONPATH=$SITE nice -n 10 timeout ${TMO:-9000} $PY -u form_s.py release_ls $START $O --harm 15,17,19,21,23 --joint 1 --kmax 23 \
  --jac qd --jac_by 15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --nk_pc=$PCF --tol 1e-48 --tol_h 1e-44 \
  --ddelta 1e-25 --threads 8 --outer 1 --inner_chord 0 --step_est $EST --nk_long 1 --nk_step_tol -1 --nk_max $MAXP \
  --nk_cap_s $CAP --nk_stall $STALL --commit $COMMIT > $O/rls.log 2>&1
RC=$?
echo "$(( $(date -u +%s) - T0 )) s, rc $RC" > $O/wall.txt
echo "$NAME end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, rc $RC" >> $O/run.log
