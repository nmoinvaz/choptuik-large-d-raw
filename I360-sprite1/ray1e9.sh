#!/bin/bash
export CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 OPENBLAS_NUM_THREADS=1
cd $HOME/w360r/solver/proof
D=$HOME/out360r/ray_h1e-9
P7=$($HOME/venv/bin/python -I -c "import json; print(','.join(json.load(open('data/A_M2_chart_M7.json'))['p']))")
A="--M=7 --h=1e-9 --tag=_rev --runsdir=$D --x=$P7"
nice -n 10 timeout 150m $HOME/venv/bin/python lemma6b1_cover_M.py ray --c1 $A > $HOME/out360r/ray_h1e-9.log 2>&1
echo "ray exit $?" >> $HOME/out360r/ray_h1e-9.log
