#!/bin/bash
# harmonic 13 leaves its smooth trend in D below 300. Is it the truncation (p1's harmonics 15 and up held at zero)? usage: tail13.sh THREADS CAP_MIN
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe; PYG=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/tail13; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
{ echo "forecast, written before the first solve. With harmonics 15 to 19 at zero: D 275's harmonic 13 is 1.5e-7 of h1 off its trend from D >= 300 (phase +0.284 against +0.200), first step 3.4e-8; D 250's first step is 2.2e-5 and is not taken"
  echo "(a) truncation: with 15 to 19 held at their extended values D 275's harmonic 13 is within 3e-8 of h1 of the trend, and D 250's first step is below 5e-6"
  echo "(b) not truncation: D 275's harmonic 13 stays more than 1e-7 off and D 250's first step stays above 1.5e-5"
  echo "control: the same script with the tail times 0 gives D 275's stored first step 3.38e-8"; } > $O/forecast.txt
say "start tail13 threads $T cap $2 min commit $C"
one() { # tag state scale
  local P=$O/$1; mkdir -p $P
  PYTHONPATH=$HP $PYG $HERE/tail.py $2 $P/start.npz 19 $3 > $P/tail.log 2>&1 || { say "$1: no start"; return; }
  timeout $CAP $PY -u form_s.py release_ls $P/start.npz $P --harm 5,7,9,11,13 --kmax 19 --jac qd --jac_by 9:qq,11:qq,13:qq --res od --tol 1e-30 \
    --tol_h 1e-24 --ddelta 1e-14 --threads $T --outer 8 --inner_chord 0 --commit $C > $P/rls.log 2>&1
  local rc=$?; say "$1: rc $rc | $(grep -hE '^    h(5|13) outer [0-9]+: target' $P/rls.log | sed 's/^ *//' | cut -c1-90 | tr '\n' ';') | released: $(grep -cE '^  h[0-9]+ outer .*: released' $P/rls.log) of 5"
}
one D275 $HERE/near250/D275/jump_s_D275.0000.npz 1 & one D250 $HERE/walk3_second/D250/jump_s_D250.0000.npz 1 & wait
one D275_zero $HERE/near250/D275/jump_s_D275.0000.npz 0
say "end tail13"
exit
}
