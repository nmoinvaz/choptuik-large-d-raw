#!/bin/bash
# usage: smoke2.sh HPDIR OUTDIR INPUT harm [extra flags]
HPD=$1; OUT=$2; IN=$3; HARM=$4; shift 4
S=/home/nathan/Source/site_A170; PY=/home/nathan/Source/choptuik-large-d-1058b/.venv/bin/python
mkdir -p $OUT; cd $HPD
HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$S nice -n 10 $PY -u form_s.py release_ls $IN $OUT \
  --harm $HARM --jac qd --res od --tol 1e-48 --tol_h 1e-44 --threads 8 --allow_unraw "$@" > $OUT/rls.log 2>&1
echo "rc $?" >> $OUT/rls.log
