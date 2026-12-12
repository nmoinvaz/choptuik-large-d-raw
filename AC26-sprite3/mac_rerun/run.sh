#!/bin/bash
# Mac rerun of the f1 enclosure's checks and a sample of its mutations
S=<scratch>
cd $S/w26 || exit 2
PY=$HOME/Source/venv-md720/bin/python
OUT=$S/r26
W="nice -n 10 $PY solver/proof/wavemap_f1_enclose.py"
run() { local name=$1 want=$2; shift 2; local t0=$(date +%s); "$@" > $OUT/$name.log 2>&1; local rc=$?
  local ok=BAD; [ $rc -eq $want ] && ok=OK; echo "$name rc $rc want $want $ok $(( $(date +%s) - t0 )) s" >> $OUT/summary.txt; }
: > $OUT/summary.txt
run la_sites 0 nice -n 10 $PY solver/proof/check_la_sites.py
run selftest 0 $W selftest
run enclose_f1 0 $W enclose --center $OUT/centre_f1.json --out $OUT/mac_enclose_f1.json
run enclose_f0 0 $W enclose --profile f0 --out $OUT/mac_enclose_f0.json
run displace 0 $W enclose --center $OUT/centre_f1.json --displace 3e-34
for m in gain_x01 b_x01 delta_x01 coef_kap_cone k_sign dual_mul eval_outside tmap_x; do
  run m_$m 0 $W enclose --center $OUT/centre_f1.json --mutate $m --expect-fail
done
run m_none_expectfail 1 $W enclose --center $OUT/centre_f1.json --expect-fail
echo "done $(date -u +%H:%M)" >> $OUT/summary.txt
