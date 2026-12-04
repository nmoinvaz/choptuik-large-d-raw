#!/bin/bash
# run_b552.sh: I552-macm3's kf 22 command (see run_pivots.sh) with the modecount_cx of ecca9c53, the commit whose checkout
# made kf22.json (hp pins multidouble =4.1.0), on this machine. hpkernel is the venv's (hp 90fa4f57), as in V0 and V1.
# Refuses to overwrite.
set -u
here=$(cd "$(dirname "$0")" && pwd)
raw=$(cd "$here/../.." && pwd)
py=$HOME/Source/choptuik-1157/.venv/bin/python
seed=$HOME/Source/choptuik-large-d/hp/data/seeds/local/up23_D61.0264.npz
d=$HOME/Source/choptuik-1169-b552/hp
out="$here/pivots_kf22_b552"
[ -e "$out.json" ] && { echo "$out.json exists"; exit 2; }
mkdir -p "$d/data"
cp -n "$raw/I244-macm3/kf22/hp_data_after/modecount_state_D61.0264_M48_kf22.npz" "$d/data/"
(cd "$d" && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 "$py" -I modecount_pivots.py "$seed" 2.0510 0 --M=48 --kf=22 \
   --fmax=1e-15 --json="$out.json" > "$out.log" 2>&1)
echo "pivots_kf22 b552 exit $? at $(date -u +%FT%TZ)" >> "$here/exits.txt"
