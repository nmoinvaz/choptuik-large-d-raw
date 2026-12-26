#!/bin/bash
# usage: cover.sh [--mutate=...]
M=~/wmbox2rev/solver/inner_conv/mode_box_review.py; L=~/inmb2a/lines; cd ~/wmbox2rev/solver/inner_conv
for re in -0.1 1.5; do
  if [ $re = 1.5 ]; then F="$L/a_p15.jsonl"; else F="$L/a_m01_1.jsonl $L/a_m01_2.jsonl $L/a_m01_3.jsonl $L/a_m01_4.jsonl $L/a_m01_5.jsonl"; fi
  echo "== re $re $*"; nice -n 10 ~/venv/bin/python $M cover ~/outmbox2rev/poly/a.json $F --re=$re --fields=$HOME/inmb2a/center/f2a.npz --cert=$HOME/outmbox2rev/cert_sub.json "$@"; echo "rc $?"
done
