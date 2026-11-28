#!/bin/bash
# Usage: run_ddet.sh NAME STATE OUT [--mutate=hionly]   #1111 stage 1: ell_ddm.py det at lambda 0.122, kappa 0.35, 2 threads, nice 10, caffeinate, 28800 s cap.
set -u
NAME=$1; STATE=$2; OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd)
export OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
source "$HOME/Source/venv-macm3-1058b/bin/activate"
cd "$HOME/Source/choptuik-ell1fast/solver/matter"
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') start $NAME pid $$"
caffeinate -is nice -n 10 python3 "$HERE/common/capped_run.py" 28800 python ell_ddm.py det "$STATE" 23.0 127 0.122 --kappa 0.35 --out "$HERE/$OUT" "$@"
RC=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') end $NAME exit=$RC"
echo "$RC" > "$HERE/$NAME.exit"
