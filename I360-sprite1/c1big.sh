#!/bin/bash
export CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 OPENBLAS_NUM_THREADS=1
cd $HOME/w360r/solver/proof
D2=$HOME/out360r/ray_h1e-9_c1
P7=$($HOME/venv/bin/python -I -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
A="--M=7 --h=1e-9 --tag=_rev --runsdir=$D2 --x=$P7"
nice -n 10 $HOME/venv/bin/python lemma6b1_cover_M.py c1check $A > $HOME/out360r/c1big_clean.log 2>&1; echo "c1check exit $?" >> $HOME/out360r/c1big.out
nice -n 10 $HOME/venv/bin/python lemma6b1_cover_M.py c1check --mutate=nov $A > $HOME/out360r/c1big_nov.log 2>&1; echo "c1check nov exit $?" >> $HOME/out360r/c1big.out
nice -n 10 $HOME/venv/bin/python lemma6b1_cover_M.py c1check --mutate=far $A > $HOME/out360r/c1big_far.log 2>&1; echo "c1check far exit $?" >> $HOME/out360r/c1big.out
