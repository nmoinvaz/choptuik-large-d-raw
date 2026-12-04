#!/bin/bash
# run_segscan.sh: det M at the one lambda of #473's D 30.0688 M64 evals whose arg det differs from V0's (the b473 modecount_cx on the
# venv's hpkernel, as run_b473.sh), with one end of the Taylor-segment plan moved one ulp: every end that comes from a
# `plan_path` step (the last two of a node's ends follow from the one before), up then down, after a control with no move.
# Four at a time; each variant refuses to overwrite its files.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=/home/nathan/Source/choptuik-large-d-raw
py=$HOME/Source/choptuik-1157/.venv/bin/python
one() {
  tag=$(echo "$1" | tr ':+' '_p')
  out="$here/segscan/seg_$tag"
  [ -e "$out.json" ] && { echo "$out.json exists"; return; }
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I "$here/sample_det.py" "$HOME/Source/choptuik-1169-b473/hp" \
    "$raw/I609-macm3/states/modecount_state_D30.0688_M64.npz" "$raw/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" \
    "$out.json" --M=64 --points=1.0877727272727267,4.79811235253509 --seg="$1" > "$out.log" 2>&1
  echo "segscan $1 exit $? at $(date -u +%FT%TZ)" >> "$here/segscan/exits.txt"
}
export -f one; export here raw py
ends="0:1 0:2 0:3 0:4 0:5 1:1 1:2 1:3 2:1 2:2 2:3 3:1 3:2 3:3 4:1 4:2 4:3 4:4"
{ echo "0:1:0"; for e in $ends; do echo "$e:+1"; done; for e in $ends; do echo "$e:-1"; done; } | xargs -P 4 -I{} bash -c 'one {}'
echo "segscan done at $(date -u +%FT%TZ)" >> "$here/segscan/exits.txt"
