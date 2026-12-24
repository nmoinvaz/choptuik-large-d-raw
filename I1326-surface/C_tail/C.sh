#!/bin/bash
# #1326 part C: a win2 h13 state at M 32 resampled to M 48, then harmonics 13, 15, 17 released (B_tail/B.sh's recipe),
# and 19 when h17 still moves Delta by more than 1e-14. 6 rayon threads, 5 h a point, nothing past END (epoch seconds).
#     C.sh D         the point, in D<value>/
#     C.sh D move    the control: harmonic 13 alone from the resampled state moved by 1e-10, in D<value>_moved/
#     C.sh D step    harmonics 13, 15, 17 from the accepted h13 step that the disk stop left in D<value>_disk/
#     C.sh D resume  the fallback, check and 19 of D<value>/, whose release ran
# A harmonic left unreleased is run again from its saved state with --tol 1e-44 (rls_resume<n>.log, twice at most). At
# 1e-48 a full step whose inner solve ends near 1e-45 is refused, and the Delta floor rule then reads the pending
# part of a damped step as a floor.
HERE=$(cd "$(dirname "$0")" && pwd -W)
export HP=C:/Users/nathan/Source/choptuik-1326u/hp PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=6
export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$HP"
D=$1
case $D in
  360) SRC=walk3_second/D360 ;;
  519) SRC=walk3_second/D519 ;;
  300) SRC=d275k/D300 ;;
  747) SRC=walk2_second/D747 ;;
  896) SRC=walk_second/D896 ;;
  *) echo "no state for D $D"; exit 2 ;;
esac
STATE=$HERE/../../I1326-win2/$SRC/release_ls_h13_D$D.0000.npz
O=$HERE/D$D
[ "$2" = move ] && O=$HERE/D${D}_moved
[ -e $O ] && [ "$2" != resume ] && { echo "$O exists"; exit 2; }
mkdir -p $O
T0=$(date +%s)
left() { local a=$((T0 + 18000 - $(date +%s))) b=$((${END:-9999999999} - $(date +%s))); [ $b -lt $a ] && a=$b; [ $a -lt 1 ] && a=1; echo $a; }
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
cd $HP || exit 1
C=$(git rev-parse --short=8 HEAD)
say "start D $D $2 commit $C"
release() {  # state, harmonics, log, tol
  timeout $(left)s $PY -u $HERE/peak.py ${SCRIPT:-form_s.py} release_ls $1 $O/rel --harm $2 --kmax 21 \
    --jac_by 13:qq,15:qq,17:qq,19:qq --res od --tol ${4:-1e-48} --tol_h 1e-44 --ddelta 1e-25 --threads 6 --outer 8 \
    --inner_chord 0 --commit $C ${SETTLE} > $O/$3 2>&1
}
if [ "$2" != resume ]; then
if [ "$2" = step ]; then
  P=$HERE/D${D}_disk
  mkdir -p $O/rel && cp $P/rel/release_ls.jsonl $O/rel/ && cp $P/rls.log $O/rls0.log || { say "STOP: no saved step"; exit 5; }
  START=$P/rel/release_ls_h13_D$D.0000_step.npz
else
$PY -u $HERE/../B_tail/peak.py $HERE/../B_tail/resample_m.py $STATE $O/h13_M48.npz 48 > $O/resample.log 2>&1 || { say "STOP: resample"; exit 5; }
START=$O/h13_M48.npz
if [ "$2" = move ]; then
  $PY -u $HERE/move_start.py $START $O/h13_M48_moved.npz > $O/move.log 2>&1 || { say "STOP: move"; exit 5; }
  $PY -u $HERE/peak.py $HERE/settle_full.py $O/h13_M48_moved.npz $O/h13_M48_settled.npz > $O/settle.log 2>&1 \
    || { say "STOP: settle"; exit 5; }
  START=$O/h13_M48_settled.npz
fi
fi
[ "$2" = move ] && SCRIPT=$HERE/verbose.py
H0=13,15,17
[ "$2" = move ] && H0=13
release $START $H0 rls.log
say "release rc $?"
SETTLE=
fi
[ "$2" = resume ] && SCRIPT=$HERE/verbose.py
for n in 1 2; do
  K=$($PY $HERE/cpoint.py floor $O) || break
  K=${K%$'\r'}
  case $K in 13) H=13,15,17 ;; 15) H=15,17 ;; 17) H=17 ;; *) say "STOP: floor says '$K'"; exit 5 ;; esac
  [ "$2" = move ] && H=$K
  say "h$K not released: run again from its state with --tol 1e-44 (resume $n)"
  release $O/rel/release_ls_h${K}_D$D.0000.npz $H rls_resume$n.log 1e-44
  say "resume $n rc $?"
done
[ "$2" = move ] && exit 0
$PY $HERE/cpoint.py check $O > $O/check.log 2>&1; RC=$?
say "check rc $RC"
[ $RC = 0 ] || exit 3
if $PY $HERE/cpoint.py h19 $O; then
  say "h17 moves Delta by more than 1e-14: releasing 19"
  release $O/rel/release_ls_h17_D$D.0000.npz 19 rls19.log 1e-44
  say "release 19 rc $?"
  $PY $HERE/cpoint.py check $O >> $O/check.log 2>&1; RC=$?
  say "check rc $RC"
  [ $RC = 0 ] || exit 3
fi
exit 0
