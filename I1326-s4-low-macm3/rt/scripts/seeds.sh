#!/bin/bash
# the six RT starts, one thread: D 14, 15, 16 first re-solved at a J whose J step is below 1e-7
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=/Users/nathan/Source/venv-1328s4/bin/python
S=/Users/nathan/Source/out-1326s4low; cd /Users/nathan/Source/out-1326s4rt
rt() { nice -n 12 $PY src/solver/rt/series_to_rt.py "$1" $2 start/$2.rts > logs/start$2.log 2>&1; echo "start D $2: exit $?"; }
rt $S/states/s4_D11_M49_J840.txt 11
rt $S/states/s4_D12_M41_J600.txt 12
rt $S/states/s4_D13_M41_J480.txt 13
for v in "14 440 360" "15 400 320" "16 360 280"; do
  set -- $v
  (cd $S/dd && nice -n 12 $PY check.py ./ladder_newton_dd $1 41 $2 ../states/s4_D$1_M41_J$3.txt > check_D$1_J$2.log 2>&1; echo "solve D $1 J $2: exit $?")
  grep '^D ' $S/dd/check_D$1_J$2.log
  rt $S/dd/check_D$1_M41_J$2_a0.07.txt $1
done
echo seeds done
