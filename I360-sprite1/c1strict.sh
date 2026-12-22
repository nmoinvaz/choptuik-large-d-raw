#!/bin/bash
export CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 OPENBLAS_NUM_THREADS=1
cd $HOME/w360r/solver/proof
R=$HOME/raw360r/I360-win2/m7_cert015/cover/lemma6b1_runs_M7_cert015
P7=$($HOME/venv/bin/python -I -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
A="--M=7 --h=2e-14 --tag=_cert015 --runsdir=$R --x=$P7"
nice -n 10 $HOME/venv/bin/python lemma6b1_cover_M.py c1check --c1tol=1.5e-15 $A > $HOME/out360r/cover/c1check_strict.log 2>&1
echo "strict clean exit $?" >> $HOME/out360r/cover/c1check.out
nice -n 10 $HOME/venv/bin/python lemma6b1_cover_M.py c1check --c1tol=1.5e-15 --mutate=nov $A > $HOME/out360r/cover/c1check_strict_nov.log 2>&1
echo "strict nov exit $?" >> $HOME/out360r/cover/c1check.out
