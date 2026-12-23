#!/bin/bash
# #1326 on the Surface laptop: second.sh below normal priority, 6 rayon threads, one BLAS/OMP thread.
#     run.sh LOG [held] D KC THREADS CAP_HOURS LO HI
powershell -NoProfile -Command "(Get-Process -Id $(cat /proc/$$/winpid)).PriorityClass='BelowNormal'"
LOG=$1; shift
exec > "$LOG" 2>&1
[ "$1" = held ] && { export HELD_ONLY=1; shift; }
export HP=C:/Users/nathan/Source/choptuik-1326u/hp PY=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
echo "start $(date -u '+%m-%d %H:%M:%S') second.sh second $*"
bash /c/Users/nathan/Source/raw-1326u/I1326-surface/second.sh second "$@"; rc=$?
echo "RUN rc $rc end $(date -u '+%m-%d %H:%M:%S')"
