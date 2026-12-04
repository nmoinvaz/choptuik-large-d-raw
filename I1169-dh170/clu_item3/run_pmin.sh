#!/bin/bash
# run_pmin.sh V: #473's D 30.0688 M64 point lambda 4.047931818181818+4.79811235253509i (V0's check 5 finds min |u_kk| one ulp off
# the stored value there) with one build: b473 (modecount_cx of bfe5fd54) or v1. Refuses to overwrite.
set -u
here=$(cd "$(dirname "$0")" && pwd)
v=$1
raw=/home/nathan/Source/choptuik-large-d-raw
py=$HOME/Source/choptuik-1157/.venv/bin/python
out="$here/pmin_$v"
[ -e "$out.json" ] && { echo "$out.json exists"; exit 2; }
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I "$here/sample_det.py" "$HOME/Source/choptuik-1169-$v/hp" \
  "$raw/I609-macm3/states/modecount_state_D30.0688_M64.npz" "$raw/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" \
  "$out.json" --M=64 --points=4.047931818181818,4.79811235253509 > "$out.log" 2>&1
echo "pmin $v exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
