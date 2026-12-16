#!/bin/bash
# FFT against dense: faster (speed) and less error (--strict), smallest M first
cd ~/Source/choptuik-fft-bench/hp
P="nice -n 10 $HOME/Source/venv-fft/bin/python fft_dmat_check.py"
run() { echo "=== $(date -u +%H:%M:%S) $*"; timeout "$@"; echo "rc=$? $(date -u +%H:%M:%S)"; }
run 1800 $P speed /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/m128/lift1231_D3.7200_M128.npz --match out --plan stored --threads 4 --reps 5
run 1800 $P rate /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/m128/lift1231_D3.7200_M128.npz --match out --plan stored --threads 4 --strict
run 3600 $P jac data/lowD_states/lowDhm_D3.2500_M96.npz --threads 4 --strict
run 3600 $P jac /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/m128/lift1231_D3.7200_M128.npz --threads 4 --strict
run 10800 $P speed /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/m128/I1153-mm5_states_small_D3.0140_M192.npz --tilt --match out --plan stored --threads 4 --reps 3
run 7200 $P rate /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/0726f216-9eae-4698-9a94-e79a55d0f725/scratchpad/m128/I1153-mm5_states_small_D3.0140_M192.npz --tilt --match out --plan stored --threads 4 --strict
