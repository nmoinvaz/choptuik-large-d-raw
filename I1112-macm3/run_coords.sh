#!/bin/bash
# Extra (not in the order): coords of the two chord states against R0 in R0's SVD bands, as #1110 did for chord035. 2 threads, nice 10.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
RAW=$(cd "$HERE/.." && pwd)
ST=$RAW/I1101-dh170/in/sol_l1kc127k070w2_D23.0000.npy
SVD=$HOME/Source/I1110-macm3-local/svd_r0.npz
export OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
source "$HOME/Source/venv-macm3-1058b/bin/activate"
cd "$HOME/Source/choptuik-ell1fast/solver/matter"
nice -n 10 python i1101_weakdir.py coords "$SVD" "$ST" self07="$HERE/sol_self07_D23.0000.npy" self069="$HERE/sol_self069_D23.0000.npy" chord05="$HERE/sol_chord05_D23.0000.npy" chord049="$HERE/sol_chord049_D23.0000.npy" > "$HERE/coords_r0.log" 2>&1
echo "exit=$?"
