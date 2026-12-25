#!/bin/bash
R=$HOME/out1328res; S=$HOME/w1328res/solver/rt/rt_shoot_check_hp.py; I=$HOME/in1328/in1328
cd ~/w1328res; echo "script at $(git rev-parse --short HEAD) + $(git status --short | wc -l) changed files" > $R/final.version
for s in d40_new d40_old s1_d4_M48 s2_d8_M48 s1_d3003_M48; do
  t0=$(date +%s)
  if [ $s = d40_old ]; then V="--vs=$R/d40_new.json"; else V=""; fi
  nice -n 10 ~/venv/bin/python $S $I/$s.rts --ends=1 --procs=4 $V --json=$R/$s.json > $R/$s.log 2>&1
  echo "$s exit $? $(( $(date +%s) - t0 )) s" >> $R/final.status
done
