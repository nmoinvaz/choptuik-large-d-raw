#!/bin/bash
# step 2: chart check on the main state (no LU), then its control with the chart's A 1% larger
R=/home/nathan/Source/raw-1274/I1274-dh610
cd /home/nathan/Source/choptuik-1274/hp
PY=/home/nathan/Source/venv-1274/bin/python
nice -n 10 $PY -u i1274/rii.py $R/main/check.jsonl /home/nathan/Source/scratch1274/main_m320.npz --sigma 6.38 --tilt --check_only --threads 8 > $R/main/check.log 2>&1
echo $? > $R/main/check.rc
nice -n 10 $PY -u i1274/rii.py $R/main/check_mutate_chart.jsonl /home/nathan/Source/scratch1274/main_m320.npz --sigma 6.38 --tilt --check_only --mutate=chart --threads 8 > $R/main/check_mutate_chart.log 2>&1
echo $? > $R/main/check_mutate_chart.rc
