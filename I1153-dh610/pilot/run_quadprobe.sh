#!/usr/bin/env bash
# #1153 step 3, quadratic predictor (t5, 5 Dec): quad_check.py, then the start |F| of the parabola through the states at
# 3.040 (p5sr), 3.0425 (replan) and 3.0430 (pilot) at D 3.03875, 3.0375 and 3.035, no Newton call (pilot.py --start_max 1e-300),
# 2 threads each. Run as: systemd-run --user --unit=i1153quadprobe bash <this file>
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
HP=$HOME/Source/choptuik-1153/hp
source ~/Source/venv-1153/bin/activate
cd $HP
nice -n 10 python3 -I i1153/quad_check.py $RAW --threads 2 > $RAW/quad_check.log 2>&1; echo $? > $RAW/quad_check.rc
while read -r D X; do
  nice -n 10 python3 i1153/pilot.py $RAW/p5sr_D3.0400_M320.npz $RAW --D $D --Delta0 $X --prev $RAW/replan_D3.0425_M320.npz \
      --prev2 $RAW/pilot_D3.0430_M320.npz --tag probeq --threads 2 --start_max 1e-300 > $RAW/probeq_$D.out 2>&1
done <<'L'
3.03875 2.394606364571
3.0375 2.383660566094
3.035 2.361133864600
L
echo done > $RAW/probeq_done.txt
