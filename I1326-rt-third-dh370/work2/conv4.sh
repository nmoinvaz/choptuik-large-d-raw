#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
R=/home/nathan/Source/choptuik-1326rt3/solver
cd /home/nathan/Source/out-1326rt3/work2
for p in 13.1111 13.8282 14.9532 16; do
  $PY mklike.py ../work/like/jump_s_D14.2032_M48.npz $p like_$p.npz
  nice -n 14 $PY $R/inner_conv/series_to_grid.py make ser_$p.npz like_$p.npz grid_$p.npz --M=48 > grid_$p.log 2>&1
  $PY s2a.py grid_$p.npz gridA_$p.npz > s2a_$p.log 2>&1
  nice -n 14 $PY $R/rt/rt_shoot_map.py gridA_$p.npz st96_$p.rts --M=96 > map_$p.log 2>&1
  echo "$p rc $?" >> conv4.status
done
echo done >> conv4.status
