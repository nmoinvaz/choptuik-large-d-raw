#!/bin/zsh
source VENV/bin/activate
cd REVIEW_CHECKOUT
for n in 1 2 3 4 5; do
  nice -n 10 python solver/proof/implosion_r_enclose.py enclose --center REVIEW_OUT/runs/centre.json --rounds $n > REVIEW_OUT/runs/rounds_$n.log 2>&1
  echo "exit $?" >> REVIEW_OUT/runs/rounds_$n.log
done
