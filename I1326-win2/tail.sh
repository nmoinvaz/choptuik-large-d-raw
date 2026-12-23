#!/bin/bash
# the tail of the second solution at D 1291: the h13 state resampled to M 48, h13 again, then harmonics 15 to 21 released
# (the options of #1098's ladder_point2.sh). Log: second_D1291/tail/rls.log and run.log.   tail.sh THREADS JAC_BY
{
HERE=$(cd "$(dirname "$0")" && pwd -W 2>/dev/null || pwd); O=$HERE/second_D1291; T=$1; JB=$2
export HP=C:/Users/nathan/Source/choptuik-second/hp PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
export PYTHONPATH="$HP"
cd $HP || exit 1
C=$(git rev-parse --short=8 HEAD)
[ -e $O/tail/run.log ] && { echo "$O/tail has a run"; exit 1; }
mkdir -p $O/tail
echo "start tail M 48 h13,15,17,19,21 jac_by $JB threads $T commit $C $(date -u '+%m-%d %H:%M:%S')" > $O/tail/run.log
$PY $HERE/resample_m.py $O/rls13/release_ls_h13_D1291.0000.npz $O/tail/h13_M48.npz 48 > $O/tail/resample.log 2>&1 || { echo "STOP: resample" >> $O/tail/run.log; exit 5; }
timeout 10h $PY -u form_s.py release_ls $O/tail/h13_M48.npz $O/tail --harm 13,15,17,19,21 --kmax 21 --jac_by $JB --res od \
  --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $T --outer 8 --inner_chord 0 --commit $C > $O/tail/rls.log 2>&1
echo "tail rc $? $(date -u '+%m-%d %H:%M:%S')" >> $O/tail/run.log
exit
}
