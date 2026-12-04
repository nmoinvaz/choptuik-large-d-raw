#!/bin/bash
# run_case.sh TAG STATE EVALS N [sample_evals.py options]: the sample on both builds (v0: multidouble 6.4.0 as hp pins it;
# v1: the same with the libm-free clu_logdet routines), one process each, results beside this script.
set -u
here=$(cd "$(dirname "$0")" && pwd)
tag=$1; state=$2; evals=$3; n=$4; shift 4
py=$HOME/Source/choptuik-1157/.venv/bin/python
for v in v0 v1; do
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I "$here/sample_evals.py" "$HOME/Source/choptuik-1169-$v/hp" \
    "$state" "$evals" "$here/${tag}_$v.npz" --n="$n" "$@" > "$here/${tag}_$v.log" 2>&1
  echo "$tag $v exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
done
