#!/bin/bash
# the held solves at D 262 and 240 stall because Newton drags harmonic 3 of p1 (gain 3e13). Here harmonic 3 is held too in the inner solve and moved by the
# outer Newton of release_ls, from the starts that stalled. usage: h3first.sh THREADS CAP_MIN
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/h3first; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
{ echo "forecast, written before the first solve. (a) the stall is harmonic 3's weak direction: from the same start harmonic 3 is released in at most 5 outer steps, and Delta is within 1e-6 of the smooth values 1.56003611 at D 262 and 1.56585929 at D 240"
  echo "(b) it is something else: harmonic 3's release fails, or Delta is more than 1e-5 from them"; } > $O/forecast.txt
say "start h3first threads $T cap $2 min commit $C"
for d in 262 240; do
  P=$O/D$d; mkdir -p $P; cp $HERE/near250/D$d/guess.npz $P/start.npz
  timeout $CAP $PY -u form_s.py release_ls $P/start.npz $P --harm 3,5,7,9,11 --kmax 13 --it_in 12 --jac qd --jac_by 9:qq,11:qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $P/rls.log 2>&1
  rc=$?; say "D$d: rc $rc | $(grep -hE '^    h3 outer [0-9]+: target' $P/rls.log | sed 's/^ *//' | cut -c1-80 | tr '\n' ';') | $(grep -E '^  h[0-9]+ outer .*: released' $P/rls.log | cut -c1-90 | tail -1)"
done
say "end h3first"
exit
}
