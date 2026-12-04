#!/bin/bash
# run_check_one.sh TAG VARIANT [modecount_check.py options]: run_check.sh for one build (v0 or v1), so the builds run side by side.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=$(cd "$here/../.." && pwd)
tag=$1; v=$2; shift 2
[ -e "$here/${tag}_$v.log" ] && { echo "refusing to overwrite ${tag}_$v.log"; exit 3; }
py=$HOME/Source/choptuik-1157/.venv/bin/python
d=$HOME/Source/choptuik-1169-$v/hp
(cd "$d" && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I modecount_check.py \
   "$raw/I609-macm3/states/modecount_state_D30.0688_M64.npz" --M=64 --threads=1 --quick \
   --regress="$raw/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" --regress_n=4 \
   --out="$here/${tag}_$v.jsonl" "$@" > "$here/${tag}_$v.log" 2>&1)
echo "$tag $v exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
