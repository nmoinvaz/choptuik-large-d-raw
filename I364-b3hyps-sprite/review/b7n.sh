#!/usr/bin/env bash
cd ~/outhypsrev/work/run
S=~/whypsrev/solver/proof/b3_hyps_review.py
ulimit -v 3500000
nice -n 10 ~/venv/bin/python $S b7new --run=. --L=1.5492760315503003e-06,4.132396254140571e-06 --out=mine_b7_newflow.json > ~/outhypsrev/b7_newflow.log 2>&1 &
nice -n 10 ~/venv/bin/python $S b7new --run=. --L=1.6809261282697664e-06,4.490458942792042e-06 --out=mine_b7_newtail.json > ~/outhypsrev/b7_newtail.log 2>&1 &
wait
