#!/bin/bash
# D 8.059375, 8.1375, 8.2 after the points-file fix (desk/d8x_M96.md); a point that leaves no converged M 96 state ends the chain
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c/d8x || exit 1
for pk in "8.059375 380" "8.1375 380" "8.2 400"; do
  set -- $pk
  echo "$(date -u '+%F %T') point D $1 ks $2 start (chain 2)" >> chain.log
  bash run_point.sh $1 $2
  if ! ls ../d$1/states/lift1231_D*_M96.npz > /dev/null 2>&1; then echo "$(date -u '+%F %T') D $1 left no converged M 96 state, chain ends" >> chain.log; exit 1; fi
  echo "$(date -u '+%F %T') point D $1 done" >> chain.log
done
echo "$(date -u '+%F %T') chain 2 done" >> chain.log
