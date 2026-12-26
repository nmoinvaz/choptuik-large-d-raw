#!/bin/bash
# the D 11 start: input on g320 with lapse top 0.99, then the double-double map; one thread
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd /Users/nathan/Source/out-1326s4rt || exit 1
LAPSE_TOP=0.99 nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python mkin.py /Users/nathan/Source/out-1326s4low/states/s4_D11_M49_J840.txt 11 start-dd/11_g320 > logs/in11_g320.log 2>&1; echo "input D 11: exit $?"
./dd_map_c.sh start-dd/11_g320.A.npz start-dd/11.rts logs/D11_g320_dd_over8.log >/dev/null 2>&1
grep -v "^map" logs/D11_g320_dd_over8.log | cut -c1-260; date -u '+%H:%M'
