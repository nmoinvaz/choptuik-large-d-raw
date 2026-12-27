#!/bin/bash
# usage: bash m64.sh FROM TO TAG48 TAG64 : lifts the refined vectors of state s20_M<FROM> to s20_M<TO>, refines, judges
F=$1; T=$2; A=$3; B=$4
C=/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv
X=/home/nathan/Source/out-1331rates/target/quick/rtshoot
P="/home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
export RAYON_NUM_THREADS=${T:-4} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-1331rates
echo "== lift $A $(date -u +%T)"
$P lift states/s20_M$F.rts bey/r_$A.bin states/s20_M$T.rts bey/vl_$B.bin; echo "rc $?"
nice -n 12 $X modes states/s20_M$T.rts --vectors=bey/vl_$B.bin --refine=3 --out=bey/r_$B.bin > logs/r_$B.log 2>&1; echo "rc $?"
$P kinds 2 states/s20_M$T.rts bey/r_$B.bin logs/r_$B.log --csv=$C | tail -3
echo "== done $B $(date -u +%T)"
