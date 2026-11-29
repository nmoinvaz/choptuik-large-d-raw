#!/bin/bash
# checks.sh <variant: base|A|B>
# Bit-identity of hp's kernel outputs between the baseline build and a variant's build, on this machine (#1122 check 1).
# base: saves the highm_check ref, scaled and jets hashes and octo_hashes' lines at ST and ST2.
# A or B: compares each against base's, then the controls, which must fail:
#   jets --mutate=kappa (the check's own control, model.rs JET_MUT_KAPPA), a ref reference with one hash changed,
#   octo_hashes --mutate_dz 1 (one ulp in the step), and scaled's own control (Ctx::mutate 6; it prints PASS only if it fires).
# jet_by_order_check (series_o against the jets of growing length, one build's own bits) runs on every variant.
# 4 threads at nice 10, one check after another.
{
V=$1
R=$HOME/Source/i1122
RAW=$R/raw
OUT=$RAW/I1122-dh370/checks_$V
BASE=$RAW/I1122-dh370/checks_base
ST=I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz
ST2=I608-dh610/restart4_d6/anm_pin3_D253.3382.npz
mkdir -p $OUT
export PYTHONPATH=$R/site_$V OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$R/venv/bin/python
cd $R/hp_$V/hp
$PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
cat $OUT/site.txt
SUM=$OUT/summary.txt
run() {  # run <name> <expected exit> [outfile] -- cmd...   (outfile: stdout goes there, stderr to the log)
  local name=$1 want=$2 f=""; shift 2
  if [ "$1" != -- ]; then f=$1; shift; fi; shift
  local t0=$(date +%s)
  { echo "# $(date -u '+%F %H:%M:%S') UTC $V: $*"; } > $OUT/$name.log
  if [ -n "$f" ]; then nice -n 10 "$@" > $OUT/$f 2>> $OUT/$name.log; else nice -n 10 "$@" >> $OUT/$name.log 2>&1; fi
  local rc=$?
  echo "exit $rc" >> $OUT/$name.log
  local ok=OK; [ $rc = $want ] || ok=MISMATCH
  echo "$(date -u +%H:%M:%S) $name: expected exit $want, got $rc, $(( $(date +%s) - t0 )) s $ok" | tee -a $SUM
}
H="$PY -X faulthandler highm_check.py"
O="$PY -X faulthandler octo_hashes.py $RAW"
: > $SUM
if [ $V = base ]; then
  run ref_save 0 -- $H ref --save=$OUT/ref.json
  run scaled_save 0 -- $H scaled --save=$OUT/scaled.json
  run jets_save 0 -- $H jets --save=$OUT/jets.json
  run octo_ST 0 octo_ST.txt -- $O $ST --threads 4 --N 6
  run octo_ST2 0 octo_ST2.txt -- $O $ST2 --threads 4 --N 6
else
  run ref_compare 0 -- $H ref --compare=$BASE/ref.json
  run scaled_compare 0 -- $H scaled --compare=$BASE/scaled.json
  run jets_compare 0 -- $H jets --compare=$BASE/jets.json
  run jets_mutate_kappa 1 -- $H jets --compare=$BASE/jets.json --mutate=kappa
  # planted control: the reference with one hash changed must fail the compare
  $PY -I - $BASE/ref.json $OUT/ref_planted.json <<'PYEOF'
import json, sys
d = json.load(open(sys.argv[1]))
def plant(o):
    if isinstance(o, dict):
        for k in o:
            if isinstance(o[k], str) and len(o[k]) == 64:
                o[k] = ("0" if o[k][0] != "0" else "1") + o[k][1:]
                return True
            if plant(o[k]):
                return True
    return False
assert plant(d["48"]), "no hash found at M = 48"
json.dump(d, open(sys.argv[2], "w"), indent=1)
PYEOF
  run ref_planted_hash 1 -- $H ref --compare=$OUT/ref_planted.json --Ms=48
  run octo_ST 0 octo_ST.txt -- $O $ST --threads 4 --N 6
  run octo_ST2 0 octo_ST2.txt -- $O $ST2 --threads 4 --N 6
  run octo_ST_mutate 0 octo_ST_mutate.txt -- $O $ST --threads 4 --N 6 --mutate_dz 1
  for n in octo_ST octo_ST2; do
    cmp -s $OUT/$n.txt $BASE/$n.txt; rc=$?
    echo "$(date -u +%H:%M:%S) $n.txt against base: cmp exit $rc (0 = identical) $([ $rc = 0 ] && echo OK || echo DIFFERS)" | tee -a $SUM
  done
  cmp -s $OUT/octo_ST_mutate.txt $BASE/octo_ST.txt; rc=$?
  echo "$(date -u +%H:%M:%S) octo_ST_mutate.txt against base: cmp exit $rc (1 = differs, the control fires) $([ $rc = 1 ] && echo OK || echo CONTROL-DID-NOT-FIRE)" | tee -a $SUM
fi
run jet_by_order 0 -- $PY -X faulthandler jet_by_order_check.py $RAW $ST --threads 4 --N 6
echo "# checks_$V done $(date -u '+%F %H:%M:%S') UTC" | tee -a $SUM
exit
}
