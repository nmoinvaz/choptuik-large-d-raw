#!/bin/bash
# usage: bash conv.sh D... : makes states/n<D>_M32.rts from the stored series
cd /home/nathan/Source/out-1331rates
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for d in "$@"; do
  nice -n 12 /home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-1331rates/solver/rt/series_to_rt.py ser/s2_D${d}_J200.txt $d states/n${d}_M32.rts --grid=128 --M=32 2>&1 | tail -1 | cut -c1-200
  nice -n 12 target/quick/rtshoot resid states/n${d}_M32.rts 2>&1 | grep -iE 'max|constraint|Delta' | head -4 | cut -c1-200
done
echo CONVDONE
