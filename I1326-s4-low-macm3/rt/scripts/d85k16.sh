#!/bin/bash
# the D 8.5 start with 16 points of t per grid angle; one thread
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd /Users/nathan/Source/out-1326s4rt || exit 1
C=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s4-conv/solver/rt
P=/Users/nathan/Source/venv-1328s4/bin/python
nice -n 12 $P $C/rt_shoot_map.py start-dd/8.5m57_g320_f64.A.npz floor/D8.5_g320_dd_over16.rts --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 --dd=1 --over=16 > logs/D8.5_g320_dd_over16.log 2>&1
echo "map: exit $?"; grep -v "^map" logs/D8.5_g320_dd_over16.log | cut -c1-260
[ -e floor/D8.5_g320_dd_over16.rts ] && nice -n 12 $P $C/rt_map_constraint.py floor/D8.5_g320_dd_over16.rts > logs/D8.5_over16_con.log 2>&1
echo "constraint: exit $?"; cat logs/D8.5_over16_con.log; date -u '+%H:%M'
