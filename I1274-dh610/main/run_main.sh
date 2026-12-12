#!/bin/bash
# step 3: lam at D 3.043, M 320, tilted; dense LU at M 320 needs the cap raised (t5); max_it 16 because the factors are not stored
R=/home/nathan/Source/raw-1274/I1274-dh610
cd /home/nathan/Source/choptuik-1274/hp
export HP_DENSE_M_MAX=320
nice -n 10 timeout 48h /usr/bin/time -v /home/nathan/Source/venv-1274/bin/python -u i1274/rii.py $R/main/rii_m320.jsonl \
  /home/nathan/Source/scratch1274/main_m320.npz --sigma 6.38 --tilt --threads 8 --max_it 16 > $R/main/rii_m320.log 2> $R/main/rii_m320.time
echo $? > $R/main/rii_m320.rc
