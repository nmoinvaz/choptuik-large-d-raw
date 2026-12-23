#!/bin/bash
# #1326: harmonic 13, then 15, freed by full solves at each D (h13full.sh, h15full.sh), one D at a time behind the walk.
# Each solve first waits until the machine's CPU use has stayed under 70% for a minute.
# fullq.sh D:STATE ...   STATE is relative to this folder; "-" waits for the walk_z1p point and takes its harmonic 11 state
set -u
S=$(cd "$(dirname "$0")" && pwd)
for A in "$@"; do
  IFS=: read -r D F <<< "$A"
  if [ "$F" = - ]; then
    wait-arriba log $S/walk_z1p/run.log -p "D $D: solved, harmonic|STOP:" --existing --timeout 12h > /dev/null 2>&1
    F=walk_z1p/D$D/rls/release_ls_h11_D$(printf %.4f $D).npz
    grep -q "D $D: solved, harmonic" $S/walk_z1p/run.log || { echo "D $D: the walk has no such point"; continue; }
  fi
  wait-arriba cpu --below 70 --for 1m --timeout 24h > /dev/null || exit
  nice -n 9 bash $S/h13full.sh $D $F
  X=h13_z1/D${D}_full/jump_s_D$(printf %.4f $D).npz
  [ -s $S/$X ] || continue
  wait-arriba cpu --below 70 --for 1m --timeout 24h > /dev/null || exit
  nice -n 9 bash $S/h15full.sh $D $X
done
