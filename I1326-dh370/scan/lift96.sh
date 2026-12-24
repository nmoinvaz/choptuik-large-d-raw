#!/bin/bash
# lift96.sh D SRCSTATE THREADS M...: resample an M 64 all-free state to each M (new kernel venv-1326k) and solve at deg 0, kc 330
D=$1; SRC=$2; TH=$3; shift 3
R=$HOME/Source/rawpush.1326d/I1326-dh370/scan/full/lift
for M in "$@"; do
  mkdir -p $R/rs${M}_M${M}_knone_D$D
  HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 nice -n 10 $HOME/Source/venv-1326k/bin/python $HOME/Source/out-1326d/resample_m.py $SRC $R/rs${M}_M${M}_knone_D$D/seed.npz $M
  PYV=$HOME/Source/venv-1326k/bin/python DEG=0 KC=330 bash $HOME/Source/out-1326d/solve.sh rs${M}_M${M}_knone_D${D}_s $D $R/rs${M}_M${M}_knone_D$D/seed.npz 1 200 none dd qd 1e-26 $TH
done
