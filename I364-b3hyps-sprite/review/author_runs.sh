#!/usr/bin/env bash
cd ~/whypsrev/solver/proof
for c in sym sigma ell delta s1; do
  ( ulimit -v 3500000; nice -n 10 ~/venv/bin/python b3_hyps_check.py $c --json=$HOME/outhypsrev/author_$c.json > ~/outhypsrev/author_$c.log 2>&1; echo "$c exit $?" >> ~/outhypsrev/author_exits.txt )
done
