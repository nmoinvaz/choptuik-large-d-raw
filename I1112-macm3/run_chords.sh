#!/bin/bash
# #1112 chord steps 1 to 4 (cases (i), (ii) and their controls), 2 threads, nice 10, caffeinate, each capped at 7200 s; a failing step stops the chain.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
RAW=$(cd "$HERE/.." && pwd)
IN=$RAW/I1101-dh170/in
REC=$IN/l1kc127k070w2.jsonl
ST=$IN/sol_l1kc127k070w2_D23.0000.npy
SVD=$HOME/Source/I1110-macm3-local/svd_r0.npz
export OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 D18_DIR=$HOME/Source/choptuik-ell1fast/solver/matter
source "$HOME/Source/venv-macm3-1058b/bin/activate"
cd "$HOME/Source/choptuik-ell1fast/solver/matter"
step() {
  local name=$1 kap=$2
  echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') start $name" | tee -a "$HERE/exits_chords.txt"
  caffeinate -is nice -n 10 python3 "$HERE/common/capped_run.py" 7200 python i1101_weakdir.py chord "$SVD" "$REC" "$ST" 23.0 "kappa=$kap" "$HERE/sol_${name}_D23.0000.npy" > "$HERE/chord_$name.log" 2>&1
  local rc=$?
  echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') end $name exit=$rc" | tee -a "$HERE/exits_chords.txt"
  [ $rc -eq 0 ] || { echo "stopped at $name" | tee -a "$HERE/exits_chords.txt"; exit $rc; }
}
step self07 0.7
step self069 0.69
step chord05 0.5
step chord049 0.49
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') chords done" | tee -a "$HERE/exits_chords.txt"
