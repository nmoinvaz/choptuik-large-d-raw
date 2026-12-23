#!/bin/sh
# after grid points (1,1) and (2,0): fit the start over the tuned points, then Newton at radius 0.12
O=$HOME/Source/out-1326x
cd $O || exit 1
wait-arriba log --existing -p 'done \(1,1\)' --timeout 40m grid/grid.out || exit 1
wait-arriba log --existing -p 'done \(2,0\)' --timeout 40m grid/grid.out || exit 1
$HOME/Source/venv-1274/bin/python -I bin/fitzero.py s2/fit1.json grid/x2_pts/i0_j0.json grid/x2_pts/i0_j1.json \
  grid/x2_pts/i1_j0.json grid/x2_pts/i1_j1.json grid/x2_pts/i2_j0.json m7x2/p1.json m7x2/geo4.json || exit 1
exec sh bin/newton_x2.sh n12 $O/s2/fit1.json auto 7 --rho=0.12
