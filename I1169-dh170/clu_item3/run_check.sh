#!/bin/bash
# run_check.sh TAG [modecount_check.py options]: modecount_check.py --quick (checks 2 and 4 at the gauge value, 5 on four
# lambda of I473-macm3's D 30.0688 M 64 evals, 6) on both builds, one after the other, one thread each.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=$(cd "$here/../.." && pwd)
tag=$1; shift
py=$HOME/Source/choptuik-1157/.venv/bin/python
for v in v0 v1; do
  d=$HOME/Source/choptuik-1169-$v/hp
  (cd "$d" && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I modecount_check.py \
     "$raw/I609-macm3/states/modecount_state_D30.0688_M64.npz" --M=64 --threads=1 --quick \
     --regress="$raw/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" --regress_n=4 \
     --out="$here/${tag}_$v.jsonl" "$@" > "$here/${tag}_$v.log" 2>&1)
  echo "$tag $v exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
done
