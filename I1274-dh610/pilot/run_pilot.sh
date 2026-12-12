#!/bin/bash
# step 1: the control through the same path (D 3.044375, tau-mapped M' 128, untilted)
R=/home/nathan/Source/raw-1274/I1274-dh610
cd /home/nathan/Source/choptuik-1274/hp
nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1274/bin/python -u i1274/rii.py $R/pilot/rii_m128.jsonl \
  /home/nathan/Source/scratch1274/pilot_m128.npz --sigma 6.3318 --threads 8 > $R/pilot/rii_m128.log 2> $R/pilot/rii_m128.time
echo $? > $R/pilot/rii_m128.rc
