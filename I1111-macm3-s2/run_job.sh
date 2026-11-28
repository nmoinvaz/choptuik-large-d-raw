#!/bin/bash
# Usage: run_job.sh NAME STUB_OR_MAP STATE TAG PIN [EXTRA ARGS...]    #1111 stage 2 at k_c 127: ell_orth.py root, 2 Rust threads, nice 10, caffeinate, 18000 s cap.
# NAME.jsonl and NAME.log beside this script; EXTRA ARGS (e.g. a different bracket or --interp) are appended, so a rerun uses another NAME.
set -u
NAME=$1; STUB=$2; STATE=$3; TAG=$4; PIN=$5; shift 5
HERE=$(cd "$(dirname "$0")" && pwd)
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=2 ELL_ORTH_B12_THREADS=2
source "$HOME/Source/venv-macm3-1058b/bin/activate"
cd "$HOME/Source/choptuik-1111s2/solver/matter"
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') start $NAME pid $$"
caffeinate -is nice -n 10 python3 "$HERE/common/capped_run.py" 18000 python3 ell_orth.py root "$STUB" "$STATE" 23.0 0.095 0.150 "$HERE/$NAME.jsonl" \
  --interp=0.094:0.151:9 --b12=rust --floors=3e-5,1e-5,1e-4,1e-6,0 --lrefs=lo,0.1225,hi --tol=1e-10 --cache=$HOME/Source/I1111s2-local/c127 --tag=$TAG --pin=$PIN "$@" > "$HERE/$NAME.log" 2>&1
RC=$?
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') end $NAME exit=$RC"
echo "$RC" > "$HERE/$NAME.exit"
