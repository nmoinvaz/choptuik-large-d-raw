#!/bin/bash
R=$HOME/out1328res; S=$HOME/w1328res/solver/rt/rt_shoot_check_hp.py; I=$HOME/in1328/in1328
for s in s1_d4_M48 s2_d8_M48; do
  nice -n 10 ~/venv/bin/python $S $I/$s.rts --ends=1 --vary=1 --procs=3 --bar=1e-29 --json=$R/$s.json > $R/$s.log 2>&1
  echo "$s exit $?" >> $R/runall2.status
done
nice -n 10 ~/venv/bin/python $S $I/s1_d3003_M48.rts --vary=1 --procs=3 --bar=1e-29 --only=seg0,seg1,seg2,seg3,seg4,seg5,seg6 --json=$R/s1_d3003_M48_segs_vary.json > $R/s1_d3003_M48_segs_vary.log 2>&1
echo "d3003segs exit $?" >> $R/runall2.status
