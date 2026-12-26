#!/bin/bash
# floor_table.sh D STATE TOP GRID: one conversion; the record is floor/D_top_grid.log, its first line the settings
cd /Users/nathan/Source/out-1326s4rt || exit 1
b=floor/D$1_top$3_g$4
echo "D $1 state $2 lapse_top $3 grid $4" > $b.log
LAPSE_TOP=$3 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 12 /Users/nathan/Source/venv-1328s4/bin/python src-topenv/solver/rt/series_to_rt.py $2 $1 $b.rts --grid=$4 >> $b.log 2>&1
echo "exit $?" >> $b.log
