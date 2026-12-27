#!/bin/bash
# lifts the D 12 zero near rate 0.2468 from M 32 to M 48, refines it, judges it
C=/home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv
X=/home/nathan/Source/out-1331rates/target/quick/rtshoot
P="/home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1331rates/solver/rt/rt_shoot_modes.py"
export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-1331rates
echo "== lift $(date -u +%T)"
$P lift states/n12_M32.rts bey/v_d12x.bin states/n12_M48.rts bey/vl_d12x48.bin; echo "rc $?"
timeout 3000 nice -n 12 $X modes states/n12_M48.rts --vectors=bey/vl_d12x48.bin --refine=2 --out=bey/r_d12x48.bin > logs/r_d12x48.log 2>&1; echo "rc $?"
$P kinds 2 states/n12_M48.rts bey/r_d12x48.bin logs/r_d12x48.log --csv=$C | tail -3
echo "== done $(date -u +%T)"
