#!/bin/bash
# runs the four states that fix the bar, one after the other
for s in s1_d4_M48 s2_d8_M48 s1_d3003_M48; do
  nice -n 10 ~/venv/bin/python ~/w1328res/solver/rt/rt_shoot_check_hp.py ~/in1328/in1328/$s.rts --ends=1 --json=$HOME/out1328res/$s.json > $HOME/out1328res/$s.log 2>&1
  echo "$s exit $?" >> $HOME/out1328res/runall.status
done
