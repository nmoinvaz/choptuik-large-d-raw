#!/bin/bash
# #1326 part B: the D = 2,000 h13 state at M 48, then harmonics 13, 15, 17, 19 released (I1326-win2/tail.sh without 21).
# Below normal priority, 6 rayon threads.      B.sh pilot | release
powershell -NoProfile -Command "(Get-Process -Id $(cat /proc/$$/winpid)).PriorityClass='BelowNormal'"
HERE=$(cd "$(dirname "$0")" && pwd -W)
export HP=C:/Users/nathan/Source/choptuik-1326u/hp PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=6
export PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$HP"
say() { echo "$* $(date -u '+%m-%d %H:%M:%S')" >> $HERE/run.log; }
cd $HP || exit 1
C=$(git rev-parse --short=8 HEAD)
if [ "$1" = pilot ]; then
  say "start B pilot commit $C"
  $PY -u $HERE/peak.py $HERE/resample_m.py $HERE/../second_D2000/rls13/release_ls_h13_D2000.0000.npz $HERE/h13_M48.npz 48 \
    > $HERE/resample.log 2>&1 || { say "STOP: resample"; exit 5; }
  say "resampled"
  $PY -u $HERE/peak.py $HERE/pilot.py $HERE/h13_M48.npz > $HERE/pilot.log 2>&1; say "pilot rc $?"
else
  say "start B release commit $C"
  timeout 11h $PY -u $HERE/peak.py form_s.py release_ls $HERE/h13_M48.npz $HERE/rel --harm 13,15,17,19 --kmax 21 \
    --jac_by 13:qq,15:qq,17:qq,19:qq --res od --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads 6 --outer 8 \
    --inner_chord 0 --commit $C > $HERE/rls.log 2>&1
  say "release rc $?"
fi
