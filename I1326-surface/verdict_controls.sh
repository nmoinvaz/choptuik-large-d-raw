#!/bin/bash
# #1326 at D = 2,000: verdict.py's two rows must each be able to fail. Run from I1326-surface/; exit 1 if a control
# does not fire. (verdict.py itself exits 0 on FAIL, so its printed line is read.)
export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 PYTHONUTF8=1
powershell -NoProfile -Command "(Get-Process -Id $(cat /proc/$$/winpid)).PriorityClass='BelowNormal'"
HP=C:/Users/nathan/Source/choptuik-1326u/hp PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
H=second_D2000/jump/jump_s_D2000.0000.npz; F=second_D2000/rls13/release_ls_h13_D2000.0000.npz; bad=0
echo "control 1: the held state as the final one; the residual row must FAIL"
o=$($PY verdict.py $HP second 2000 $H $H 1.50446 1.50447); echo "$o"
grep -q "FAIL  full residual" <<< "$o" || bad=1
echo "control 2: a range that excludes Delta; the range row must FAIL"
o=$($PY verdict.py $HP second 2000 $F $H 1.50447 1.50448); echo "$o"
grep -q "FAIL  Delta in" <<< "$o" || bad=1
echo "controls $([ $bad = 0 ] && echo fired || echo DID NOT FIRE)"; exit $bad
