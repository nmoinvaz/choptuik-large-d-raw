#!/bin/bash
# D 275 and 300 again with 1.3 times the horizon series' terms: harmonic 13 was off its trend at 275 (ks 430). Starts: the stored held states. usage: d275k.sh THREADS CAP_MIN
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp; PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/d275k; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
{ echo "forecast, written before the first solve. (a) the series was too short: with ks 560 D 275's harmonic 13 has phase +0.199 +- 0.005 and first step below 1e-8; with ks 610 D 300's harmonic 13 moves by less than 1e-8 of h1 from the stored state"
  echo "(b) not: D 275's phase stays above +0.22"; } > $O/forecast.txt
say "start d275k threads $T commit $C"
one() { # D ks held_state
  local P=$O/D$1; mkdir -p $P
  $PY $HERE/variant_state.py $HP $3 $P/start.npz ks=$2 > $P/start.log 2>&1 || { say "D$1: no start"; return; }
  timeout $CAP $PY -u form_s.py release_ls $P/start.npz $P --harm 5,7,9,11,13 --kmax 13 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $P/rls.log 2>&1
  local rc=$?; say "D$1: ks $2 rc $rc | $(grep -hE '^    h13 outer [0-9]+: target' $P/rls.log | sed 's/^ *//' | cut -c1-75 | tr '\n' ';') | released: $(grep -cE '^  h[0-9]+ outer .*: released' $P/rls.log) of 5 | $(grep -E '^  the full system' $P/rls.log | cut -c1-200)"
}
one 275 560 $HERE/near250/D275/jump_s_D275.0000.npz; one 300 610 $HERE/walk3_second/D300/jump_s_D300.0000.npz
say "end d275k"
exit
}
