#!/bin/bash
PY=/home/nathan/Source/venv-m937/bin/python
O=/home/nathan/Source/out-360s5
B=$O/boxes/box_M5_s2b_1e-16.json
P=$(cat $O/p_s2b.txt)
run() { echo "=== $*"; "$@" 2>&1 | cut -c1-300 | tail -${TAILN:-6}; echo "exit ${PIPESTATUS[0]}"; }
run $PY certify_M_recheck.py $B
run $PY certify_M_recheck.py $B --mutate
run $PY certify_M_sys.py selftest
run $PY certify_M_sys.py selftest --mutate=coupling
run env CERTIFY_M_PREC=512 $PY certify_M.py startcheck 5
run env CERTIFY_M_PREC=512 $PY certify_M.py startcheck 5 --mutate
run env CERTIFY_M_PREC=512 $PY $O/startcheck_p.py
run env CERTIFY_M_PREC=512 $PY $O/startcheck_p.py --mutate
run $PY certify_M.py crosscheck 5 --p=$P
run $PY certify_M.py crosscheck 5 --p=$P --mutate
