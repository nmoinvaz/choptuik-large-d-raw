#!/bin/bash
# the controls of P1 and P3 on the real runs (from solver/proof/ of choptuik-oldtasks-1159 at 45bbf308)
#   run_controls.sh perturb: the M = 1 box with --perturb=qr:3 (its JSON must differ from A_box.json)
#   run_controls.sh drop:    row 11 with --drop=numpy.linalg.qr (the monitoring must report the qr site unwrapped)
OUT=/home/nathan/Source/choptuik-large-d-raw/I1159-dh370
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /home/nathan/Source/choptuik-oldtasks-1159/solver/proof || exit 9
case $1 in
perturb)
    nice -n 10 $PY detla_audit.py --log=$OUT/X_box --perturb=qr:3 -- certify_M2.py box 1 --chart=data/A_M2_chart_M1.json --h=1e-6 --w=0 --out=$OUT/X_box.json --log=$OUT/X_box.certlog > $OUT/X_box.out 2>&1; echo "perturbed box exit $?";;
drop)
    mkdir -p $OUT/D_runs && cp lemma6b1_runs_M3_cert/ray.json $OUT/D_runs/
    P3=$($PY -c "import json; print(','.join(json.load(open('lemma6b1_runs_M3_cert/ray.json'))['x']))")
    nice -n 10 $PY detla_audit.py --log=$OUT/D_row --drop=numpy.linalg.qr -- lemma6b1_cover_M.py row --M=3 --h=1.1e-9 --x=$P3 --j=11 --runsdir=$OUT/D_runs > $OUT/D_row.out 2>&1; echo "drop-qr row exit $?";;
esac
