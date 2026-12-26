#!/bin/bash
cd ~/wthirdrev/solver/inner_conv
PY=$HOME/venv/bin/python; C=$HOME/in361third/third_56.json; R=$HOME/in361third/nk_third.json; F=$HOME/outthirdrev/final
Q=--quoted=1.38529861768146314533910544,5.2e-25
run() { name=$1; shift; ( ulimit -v 3000000; nice -n 10 "$@" > $F/$name.log 2>&1; echo "exit $?" >> $F/$name.log ); echo "$name: $(tail -1 $F/$name.log)"; }
run chain_real $PY -I third_review.py chain $C $R $Q --fres=$HOME/outthirdrev/fres.npz
run chain_note $PY -I third_review.py chain $C $R
run chain_Z $PY -I third_review.py chain $C $R $Q --mutate=Z
run chain_Y0 $PY -I third_review.py chain $C $R $Q --mutate=Y0
run chain_kappa $PY -I third_review.py chain $C $R $Q --mutate=kappa
run chain_ctl_shift $PY -I third_review.py chain $C $HOME/in361third/third_56_record_shift.json
run chain_ctl_inverse $PY -I third_review.py chain $C $HOME/in361third/third_56_record_inverse.json
run settings $PY -I third_review.py settings $C $R
run settings_kappa $PY -I third_review.py settings $C $R --mutate=kappa
