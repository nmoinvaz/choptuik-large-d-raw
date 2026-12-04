#!/bin/bash
# run_b473h.sh: run_b473.sh with the hpkernel (Rust extension and Python driver) of bfe5fd54 as well, built here by maturin
# from that checkout and unpacked at $HPK, in place of the venv's (hp 90fa4f57). Refuses to overwrite.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=/home/nathan/Source/choptuik-large-d-raw
py=$HOME/Source/choptuik-1157/.venv/bin/python
HPK=${HPK:-/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/hpk_b473}
out="$here/d30m64_b473h"
[ -e "$out.json" ] && { echo "$out.json exists"; exit 2; }
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I "$here/sample_det.py" "$HOME/Source/choptuik-1169-b473/hp" \
  "$raw/I609-macm3/states/modecount_state_D30.0688_M64.npz" "$raw/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" \
  "$out.json" --M=64 --points=1.0877727272727267,4.79811235253509:0.124,0.0 --pypath="$HPK" > "$out.log" 2>&1
echo "d30m64 b473h exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
