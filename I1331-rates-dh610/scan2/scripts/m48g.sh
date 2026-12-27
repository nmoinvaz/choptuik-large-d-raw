#!/bin/bash
# usage: bash m48g.sh S32 S48 VECS TAG [THREADS] : lifts the vectors of an M 32 state to M 48, refines and judges them
S32=$1; S48=$2; V=$3; T=$4
C=/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv
X=/home/nathan/Source/out-1331rates/target/quick/rtshoot
P="/home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
export RAYON_NUM_THREADS=${5:-2} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-1331rates
echo "== lift $T $(date -u +%T)"
$P lift $S32 $V $S48 bey/vl_$T.bin; echo "rc $?"
timeout 3000 nice -n 12 $X modes $S48 --vectors=bey/vl_$T.bin --refine=3 --out=bey/r_$T.bin > logs/r_$T.log 2>&1; echo "rc $?"
$P kinds 2 $S48 bey/r_$T.bin logs/r_$T.log --csv=$C | tail -8
echo "== done $T $(date -u +%T)"
