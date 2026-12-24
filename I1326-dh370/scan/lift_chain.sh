#!/bin/bash
# lift_chain.sh D THREADS: M 64 state of the walk -> M 80 (solve) -> M 96 (solve from the M 80 state)
D=$1; TH=$2; R=$HOME/Source/rawpush.1326d/I1326-dh370/scan/full/lift
$HOME/Source/out-1326d/lift96.sh $D $R/M64_knone_D${D}_d5/jump_s_D$(printf %.4f $D).npz $TH 80
grep -q "^  converged;" $HOME/Source/out-1326d/logs/solve_rs80_M80_knone_D${D}_s.log || { echo "M 80 at D $D not converged: chain stops"; exit 1; }
$HOME/Source/out-1326d/lift96.sh $D $R/rs80_M80_knone_D${D}_s/jump_s_D$(printf %.4f $D).npz $TH 96
