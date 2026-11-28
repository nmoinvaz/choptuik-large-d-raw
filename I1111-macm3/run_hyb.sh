#!/bin/bash
# Usage: run_hyb.sh NAME STUB STATE [--pin=STATEBLOB,STUBBLOB]   #1111 stage 1 bar 3: one hybrid evaluation at lambda 0.122
# (d18_secant.py scan: float64 blocks 0-11, double-double block 12 by Rust), 2 Rust threads, nice 10, caffeinate, 14400 s cap.
set -u
NAME=$1; STUB=$2; STATE=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd)
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=2
source "$HOME/Source/venv-macm3-1058b/bin/activate"
cd "$HOME/Source/choptuik-ell1fast/solver/matter"
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') start $NAME pid $$"
caffeinate -is nice -n 10 python3 "$HERE/common/capped_run.py" 14400 python d18_secant.py scan "$STUB" "$STATE" 23.0 0.122 "$HERE/$NAME.jsonl" --b12=rust --b12_threads=2 "$@"
RC=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') end $NAME exit=$RC"
echo "$RC" > "$HERE/$NAME.exit"
