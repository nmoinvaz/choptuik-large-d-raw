#!/bin/bash
# the D 10 and D 12 starts: input on g320 with lapse top 0.99, then the double-double map; one thread
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd /Users/nathan/Source/out-1326s4rt || exit 1
S=/Users/nathan/Source/out-1326s4low/states
for v in "10 s4_D10_M49_J1400" "12 s4_D12_M41_J600"; do
  set -- $v
  LAPSE_TOP=0.99 nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python mkin.py $S/$2.txt $1 start-dd/$1_g320 > logs/in$1_g320.log 2>&1; echo "input D $1: exit $?"
  ./dd_map_c.sh start-dd/$1_g320.A.npz start-dd/$1.rts logs/D$1_g320_dd_over8.log >/dev/null 2>&1
  grep -v "^map" logs/D$1_g320_dd_over8.log | cut -c1-260; date -u '+%H:%M'
done
