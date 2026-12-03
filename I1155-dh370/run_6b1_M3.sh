#!/bin/bash
# lemma 6b1(3) on the certificate's box with the guards: the C1 ray run, then rows 0..11, then check (from solver/proof/)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P3=$($PY -c "import json; print(','.join(json.load(open('lemma6b1_runs_M3_cert/ray.json'))['x']))")
RUNS=$RAW/lemma6b1_runs_M3_cert
C="--M=3 --h=1.1e-9 --runsdir=$RUNS --x=$P3"
mkdir -p $RUNS
date -u '+%F %T start 6b1(3) ray'
nice -n 10 $PY -u lemma6b1_cover_M.py ray --c1 $C > $RAW/cover_M3_cert_ray.log 2>&1; echo "ray exit $?"
date -u '+%F %T ray done'
