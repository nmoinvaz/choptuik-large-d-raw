#!/bin/bash
# run_pivots.sh TAG: I552-macm3's kf 22 command (modecount_pivots.py on D 61.0264, M 48, kf 22, lambda 2.0510 + 0 i, one
# thread) with each build's own modecount_cx, one after the other; the saved state of I244-macm3 (sha256 7dd8e814...) is
# copied into the checkout's hp/data first, as the stored run had it.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=$(cd "$here/../.." && pwd)
tag=$1
py=$HOME/Source/choptuik-1157/.venv/bin/python
seed=$HOME/Source/choptuik-large-d/hp/data/seeds/local/up23_D61.0264.npz
for v in v0 v1; do
  d=$HOME/Source/choptuik-1169-$v/hp
  cp -n "$raw/I244-macm3/kf22/hp_data_after/modecount_state_D61.0264_M48_kf22.npz" "$d/data/" 2>/dev/null || {
    mkdir -p "$d/data"; cp -n "$raw/I244-macm3/kf22/hp_data_after/modecount_state_D61.0264_M48_kf22.npz" "$d/data/"; }
  (cd "$d" && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I modecount_pivots.py "$seed" 2.0510 0 --M=48 --kf=22 \
     --fmax=1e-15 --json="$here/${tag}_$v.json" > "$here/${tag}_$v.log" 2>&1)
  echo "$tag $v exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
done
