#!/bin/bash
cd ~/w89b/solver/factored_s
prev=$HOME/out89b/in/z50_ks320_K620.json
for D in 50.05 50.1 50.15 50.2 50.25 50.3 50.4 50.5 50.7 51; do
  nice -n 10 ~/venv/bin/python join2_krawczyk.py --polish --D=$D --state=$prev --ks=100 --K=160 --steps=5 --bits=1000 --out=$HOME/out89b/dline/z_$D.json > $HOME/out89b/dline/pol_$D.log 2>&1
  echo "D $D exit $?" >> $HOME/out89b/dline/summary.log
  prev=$HOME/out89b/dline/z_$D.json
done
prev=$HOME/out89b/in/z50_ks320_K620.json
for D in 49.95 49.9 49.8 49.7 49.5 49.3 49.0; do
  nice -n 10 ~/venv/bin/python join2_krawczyk.py --polish --D=$D --state=$prev --ks=100 --K=160 --steps=5 --bits=1000 --out=$HOME/out89b/dline/z_$D.json > $HOME/out89b/dline/pol_$D.log 2>&1
  echo "D $D exit $?" >> $HOME/out89b/dline/summary.log
  prev=$HOME/out89b/dline/z_$D.json
done
