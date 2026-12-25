#!/bin/zsh
# the states of ingoing_ray.py's STATES, from the raw clone's origin/main into a tree
R=/Users/nathan/Source/choptuik-large-d-raw
O=/Users/nathan/Source/out-1326gl/rawtree
cd /Users/nathan/Source/choptuik-1326gl/choptuik-large-d/hp
grep -o '"I[0-9][^"]*npz"' ingoing_ray.py | tr -d '"' | while read p; do
  mkdir -p $O/${p:h}
  [[ -s $O/$p ]] || git -C $R show origin/main:$p > $O/$p || echo "MISSING $p"
done
