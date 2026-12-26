# w3.sh: solution 3 below D 8.8 with the center series in double-double
cd ~/Source/out-lowd; export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python; date -u +%T > w3.log
if [ ! -e s3/walk.jsonl ]; then
  mkdir -p s3/states; for f in start/states/*.gz; do b=${f##*/}; gunzip -c $f > s3/states/${b%.gz}; done
  $PY -c '
import json
for l in open("start/walk.jsonl"):
    r = json.loads(l)
    if r["solution"] == 3 and float(r["D"]) <= 12 and abs(r["J_step"]) < 1e-6: print(json.dumps(r))' > s3/walk.jsonl
fi
cp bin_dd s3/bin/ladder_newton_e; echo 4 > s3/threads; echo 1e-7 > s3/tol
$PY series_low.py walk s3 3 9.1 8.5 --seed=none --aim=1e-7 --Jmin=1000 --Jmax=1500 --dJ=100 >> w3.log 2>&1
$PY series_low.py walk s3 3 8.2 7.9 --seed=none --aim=1e-7 --Jmin=1400 --Jmax=2400 --dJ=150 >> w3.log 2>&1
$PY series_low.py walk s3 3 7.6 --seed=none --aim=1e-7 --Jmin=1900 --Jmax=3200 --dJ=200 >> w3.log 2>&1
echo END >> w3.log
