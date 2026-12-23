#!/bin/bash
# harmonic 13 of the second solution at D 262 and 240: h3first released 3 to 11. Longer horizon series (ks >= 2 (D - 2) + 20, at least 500), every
# harmonic checked again. usage: h13fin.sh THREADS CAP_MIN
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp; PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/h13fin; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
{ echo "forecast, written before the first solve. (a) harmonic 13 is released with a first step below 1e-7 (of the state's scale) and its phase is +0.194 +- 0.005 at D 262 and +0.186 +- 0.005 at D 240; Delta moves by less than 1e-10 from h3first's"
  echo "(b) it is not: a second cause besides the short series"; } > $O/forecast.txt
say "start h13fin threads $T cap $2 min commit $C"
one() { # D ks released_h11_state
  local P=$O/D$1; mkdir -p $P
  for i in $(seq 1 240); do [ -e "$3" ] && grep -q "^D$1: rc" $HERE/h3first/run.log && break; wait-arriba log --existing --pattern "^D$1: rc" --timeout 90m "$HERE/h3first/run.log" > /dev/null 2>&1; done
  [ -e "$3" ] || { say "D$1: no released state"; return; }
  $PY $HERE/variant_state.py $HP $3 $P/start.npz ks=$2 > $P/start.log 2>&1 || { say "D$1: no start"; return; }
  timeout $CAP $PY -u form_s.py release_ls $P/start.npz $P --harm 3,5,7,9,11,13 --kmax 13 --it_in 12 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $P/rls.log 2>&1
  local rc=$?; say "D$1: ks $2 rc $rc | $(grep -hE '^    h13 outer [0-9]+: target' $P/rls.log | sed 's/^ *//' | cut -c1-75 | tr '\n' ';') | released: $(grep -cE '^  h[0-9]+ outer .*: released' $P/rls.log) of 6 | $(grep -E '^  the full system' $P/rls.log | cut -c1-200)"
}
one 262 560 $HERE/h3first/D262/release_ls_h11_D262.0000.npz; one 240 520 $HERE/h3first/D240/release_ls_h11_D240.0000.npz
say "end h13fin"
exit
}
