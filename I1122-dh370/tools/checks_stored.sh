#!/bin/bash
# checks_stored.sh <variant: A|B|base>
# Bit-identity of a variant's hp build against the STORED reference files of the raw repository (AGENTS.md: a build on a
# new machine is checked against them at the resolutions whose plan is stored), #1122 check 1 without a same-machine
# baseline build. Every comparison has a control that must fail:
#   ref --compare T81/ref_main.json --Ms=48,64,80      control: the same file with one hash changed (exit 1)
#   scaled --compare T81/scaled_main.json              control: scaled's own (Ctx::mutate 6); prints PASS only if it fires
#   jets --compare anm-mac/jets_inputs/jets_inputs.json  control: --mutate=kappa (exit 1)
# octo_hashes at ST and ST2 (the octo-double kernel) have no stored reference: their lines are written for a cmp against
# another build's, with --mutate_dz 1 as the control. jet_by_order_check runs on every variant. Default threads (2).
{
V=$1
R=$HOME/Source/i1122
RAW=$R/raw
OUT=$RAW/I1122-dh370/checks_stored_$V
ST=I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz
ST2=I608-dh610/restart4_d6/anm_pin3_D253.3382.npz
SREF=$RAW/T81/ref_main.json
SSC=$RAW/T81/scaled_main.json
SJET=$RAW/anm-mac/jets_inputs/jets_inputs.json
mkdir -p $OUT
export PYTHONPATH=$R/site_$V OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$R/venv/bin/python
cd $R/hp_$V/hp
$PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
cat $OUT/site.txt
{ date -u '+start %F %H:%M:%S UTC'; git -C .. rev-parse HEAD; sha256sum $SREF $SSC $SJET $RAW/anm-mac/jets_inputs/jets_inputs_inputs.npz; git -C $RAW rev-parse HEAD
  echo "load $(cat /proc/loadavg)"; } > $OUT/env.txt
SUM=$OUT/summary.txt
run() {  # run <name> <expected exit> [outfile] -- cmd...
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
run ref_compare 0 -- $H ref --compare=$SREF --Ms=48,64,80
$PY -I - $SREF $OUT/ref_planted.json <<'PYEOF'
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
run jets_compare 0 -- $H jets --compare=$SJET
run jets_mutate_kappa 1 -- $H jets --compare=$SJET --mutate=kappa
run scaled_compare 0 -- $H scaled --compare=$SSC
run octo_ST 0 octo_ST.txt -- $O $ST --threads 4 --N 6
run octo_ST2 0 octo_ST2.txt -- $O $ST2 --threads 4 --N 6
run octo_ST_mutate 0 octo_ST_mutate.txt -- $O $ST --threads 4 --N 6 --mutate_dz 1
cmp -s $OUT/octo_ST_mutate.txt $OUT/octo_ST.txt; rc=$?
echo "$(date -u +%H:%M:%S) octo_ST_mutate.txt against octo_ST.txt: cmp exit $rc (1 = differs, the control fires) $([ $rc = 1 ] && echo OK || echo CONTROL-DID-NOT-FIRE)" | tee -a $SUM
run jet_by_order 0 -- $PY -X faulthandler jet_by_order_check.py $RAW $ST --threads 4 --N 6
echo "# checks_stored_$V done $(date -u '+%F %H:%M:%S') UTC" | tee -a $SUM
exit
}
