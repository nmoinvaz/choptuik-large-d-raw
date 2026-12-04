#!/bin/bash
# run_b473.sh: two of #473's stored D 30.0688 M64 evals with the modecount_cx of bfe5fd54 (the commit whose checkout made
# them: hp pins multidouble =4.0.0), on this machine: the point whose arg det differs from V0 and V1 by 2^-40 and one
# that matches. Refuses to overwrite.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=/home/nathan/Source/choptuik-large-d-raw
py=$HOME/Source/choptuik-1157/.venv/bin/python
out="$here/d30m64_b473"
[ -e "$out.json" ] && { echo "$out.json exists"; exit 2; }
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I "$here/sample_det.py" "$HOME/Source/choptuik-1169-b473/hp" \
  "$raw/I609-macm3/states/modecount_state_D30.0688_M64.npz" "$raw/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" \
  "$out.json" --M=64 --points=1.0877727272727267,4.79811235253509:0.124,0.0 > "$out.log" 2>&1
echo "d30m64 b473 exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
