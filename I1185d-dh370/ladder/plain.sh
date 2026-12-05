#!/bin/bash
# plain.sh: predict.py on the 143 targets of data/ladder_fit_band.csv, unaudited, with its time
cd ~/Source/choptuik-1185d-run/hp || exit 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
s=$(date +%s)
nice -n 10 ~/Source/venv-1169/bin/python i1087/predict.py ~/Source/rawpush.old300/I1098-mac-a/ladder_records --targets=$(cat ~/Source/i1185d-dh370-work/k2/targets.txt) --seeds=40 --out=$HOME/Source/i1185d-dh370-work/k2/plain > ~/Source/i1185d-dh370-work/k2/plain.log 2>&1
echo "exit $? seconds $(( $(date +%s) - s ))" >> ~/Source/i1185d-dh370-work/k2/plain.log
