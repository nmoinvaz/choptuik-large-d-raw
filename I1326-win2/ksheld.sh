#!/bin/bash
# the held solves that stalled at D 262 and 240 (ks 410 and 377), from the same starts with a longer horizon series only. usage: ksheld.sh THREADS CAP_MIN
{
set -u
HERE=D:/choptuik-large-d-raw/I1326-win2; HP=C:/Users/nathan/Source/choptuik-second/hp; PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
T=$1; CAP=$(( $2 * 60 )); O=$HERE/ksheld; [ ! -e $O/run.log ] || { echo "$O has a run"; exit 1; }
mkdir -p $O; cd $HP || exit 1; C=$(git rev-parse --short=8 HEAD)
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $O/run.log; }
{ echo "forecast, written before the first solve. (a) the series was too short: with ks 530 (D 262) and 520 (D 240) the plain held solves converge from the starts that stalled"
  echo "(b) harmonic 3's weak direction alone: they stall again"; } > $O/forecast.txt
say "start ksheld threads $T commit $C"
for x in "262 530" "240 520"; do set -- $x; P=$O/D$1; mkdir -p $P
  timeout $CAP $PY -u form_s.py jump $P --D $1 --states_s $HERE/near250/D$1/guess.npz --deg 0 --held 1 --mob 8 --ks $2 --kc 220 --delta fit \
    --tol 1e-26 --it_max 24 --threads $T --disc 0 --ham 0 --commit $C > $P/jump.log 2>&1
  say "D$1 ks $2: $(grep -c '^  it [0-9]*: ' $P/jump.log) steps, $(grep -E '^  (NOT )?converged' $P/jump.log | cut -c1-90)"
done
say "end ksheld"
exit
}
