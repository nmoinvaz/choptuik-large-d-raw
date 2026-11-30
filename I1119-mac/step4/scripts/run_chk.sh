#!/bin/bash
# #1119 step 4: hp (de60fa06) over multidouble release/5.1 + the review fixes of #219 (fix/dun-qun-review-5.1, nmoinvaz/multidouble#224),
# the two checks of the octo two-tangent Jacobian and of the order-by-order series on the D 229.05 state of #903 (stored plan, ks 240).
SP=/private/tmp/claude-501/-Users-nathan-Source-multidouble-i1119/05411911-1a49-4e64-a51a-273ef3b9ad15/scratchpad
OUT=$SP/step4/chkout; mkdir -p $OUT
RAW=/Users/nathan/Source/raw-i997-sonic
STATE=I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz
PY=$HOME/Source/venv-md21/bin/python
cd /Users/nathan/Source/choptuik-i1119-chk/hp || exit 2
export PYTHONPATH=$SP/step4/site_chk PYTHONDONTWRITEBYTECODE=1
{ date -u '+%F %H:%M:%S UTC'; echo "hp de60fa06 over multidouble-i1119-b51 $(git -C /Users/nathan/Source/multidouble-i1119-b51 rev-parse --short HEAD) (+ Cargo.toml: multidouble path patch)"; uname -a; } > $OUT/env.txt
nice -n 10 $PY -X utf8 jac_tangents_check.py $RAW $STATE --threads 3 --out $OUT/jac_tangents > $OUT/jac_tangents.log 2>&1; echo "exit $?" >> $OUT/jac_tangents.log
nice -n 10 $PY -X utf8 jet_by_order_check.py $RAW $STATE --threads 3 --N 6 --out $OUT/jet_by_order > $OUT/jet_by_order.log 2>&1; echo "exit $?" >> $OUT/jet_by_order.log
echo done > $OUT/done.txt
