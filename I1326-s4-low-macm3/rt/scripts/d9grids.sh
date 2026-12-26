#!/bin/bash
# float64 maps of D 9 at g256, g320 and g384 with the committed converter, and each one's constraint line
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd /Users/nathan/Source/out-1326s4rt || exit 1
C=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s4-conv/solver/rt
P=/Users/nathan/Source/venv-1328s4/bin/python
for g in 256 320 384; do
  nice -n 12 $P $C/rt_shoot_map.py floor/D9_top0.99_g$g.A.npz floor/D9_g${g}_f64_over8.rts --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > logs/D9_g${g}_f64_over8.log 2>&1
  echo "g$g map: exit $?"; grep -v "^map\|^floor/D9_top" logs/D9_g${g}_f64_over8.log | cut -c1-220
  [ -e floor/D9_g${g}_f64_over8.rts ] && nice -n 12 $P $C/rt_map_constraint.py floor/D9_g${g}_f64_over8.rts | tail -1
done
date -u '+%H:%M'
