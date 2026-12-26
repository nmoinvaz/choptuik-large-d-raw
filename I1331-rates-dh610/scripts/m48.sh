#!/bin/bash
# usage: bash m48.sh TAG32 TAG48 ; lifts M 32's vectors to M 48, refines and judges them
T=$1; U=$2
C=/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv
X=/home/nathan/Source/out-1331rates/target/quick/rtshoot
P="/home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-1331rates
echo "== lift $T $(date -u +%T)"
$P lift states/s20_M32.rts bey/v_$T.bin states/s20_M48.rts bey/vl_$U.bin; echo "rc $?"
nice -n 12 $X modes states/s20_M48.rts --vectors=bey/vl_$U.bin --refine=2 --out=bey/r_$U.bin > logs/r_$U.log 2>&1; echo "rc $?"
$P kinds 2 states/s20_M48.rts bey/r_$U.bin logs/r_$U.log --csv=$C | tail -3
echo "== done $U $(date -u +%T)"
