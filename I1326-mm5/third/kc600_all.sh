#!/bin/bash
# #1326: kc600.sh at kc 600 on the last state of every row of third_solution.csv, then on the states with harmonic 13 (and 15) free
set -u
S=$(cd "$(dirname "$0")" && pwd); cd $S
last() { ls $1/rls/release_ls_h$2_D*.npz | grep -v _step | head -n 1; }
for D in 896 747 519 425.1 360 300 250; do
  if [ $D = 896 ]; then F=walk_z1/D896_h11tol/release_ls_h11_D896.0000.npz; else F=$(last walk_z1/D$D 11); fi
  bash $S/kc600.sh 600 $D 13 $F
done
for D in $(sed -n 's/.*("third", "\([0-9.]*\)", \[("walk_z1p.*/\1/p' /Users/nathan/Source/choptuik-1326t/hp/third_solution_csv.py); do
  bash $S/kc600.sh 600 $D 13 $(last walk_z1p/D$D 11)
done
bash $S/kc600.sh 600 1291 13 $(last z1_D1291 11) _z1
bash $S/kc600.sh 600 1291 13 second_D1291/rls13/release_ls_h13_D1291.0000.npz _second
for K in 13 15; do
  for F in h${K}_z1/D*_full/jump_s_D*.npz; do D=${F#h${K}_z1/D}; D=${D%_full/*}; bash $S/kc600.sh 600 $D $K $F _h$K; done
done
