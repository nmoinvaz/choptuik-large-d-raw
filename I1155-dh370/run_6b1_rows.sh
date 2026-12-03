#!/bin/bash
# rows j of lemma 6b1(3), one process per list of rows: run_6b1_rows.sh 0,1,2,... (after the ray run)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
P3=$($PY -c "import json; print(','.join(json.load(open('lemma6b1_runs_M3_cert/ray.json'))['x']))")
RUNS=$RAW/lemma6b1_runs_M3_cert
C="--M=3 --h=1.1e-9 --runsdir=$RUNS --x=$P3"
for j in ${1//,/ }; do
  date -u "+%F %T row $j"
  nice -n 10 $PY -u lemma6b1_cover_M.py row $C --j=$j > $RAW/cover_M3_cert_row$j.log 2>&1; echo "row $j exit $?"
done
date -u '+%F %T rows done'
