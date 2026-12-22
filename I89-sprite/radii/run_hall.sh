#!/bin/bash
cd ~/w89b/solver/factored_s
run() {
  nice -n 10 ~/venv/bin/python join2_radii.py --resolvent --which=h --state=$HOME/out89b/in/z50_ks320_K620.json --ks=320 --K=520 --bits=1000 --orders=$1 --comps=0,1,2 --csv=$HOME/out89b/hall_$2.csv > $HOME/out89b/hall_$2.log 2>&1
}
for w in 0 1; do
  for c in 0 1 2 3; do
    i=$((w*4+c)); lo=$((i*41)); hi=$((lo+40)); [ $hi -gt 320 ] && hi=320
    run $(seq -s, $lo $hi) $i &
  done
  wait
done
