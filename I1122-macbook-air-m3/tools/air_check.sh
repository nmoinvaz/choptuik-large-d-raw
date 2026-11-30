#!/bin/bash
# air_check.sh <base|A|B>: same-machine hashes with one kernel (#1122), as mm5's hash_all.sh and octo_all.sh: hash_s.py at
# D 1291 (full qd Jacobian) and D 6666 (Jacobian column subset), octo_hashes.py at ST and ST2 (base also --mutate_dz 1),
# jet_by_order_check.py. nice 10, 4 threads. Starts when the 1-min load is under 2.
{
V=$1
R=$HOME/Source/i1122
RAW=$R/rawx
OUT=$R/out_$V
PY=$R/venv/bin/python
SITE=$R/site_$V
ST=I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz
ST2=I608-dh610/restart4_d6/anm_pin3_D253.3382.npz
S6666=$RAW/I1098-mm5/ladder/D20000/start/src/release_ls_h23_D6666.0000.npz
S1291=$RAW/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz
mkdir -p $OUT
export PYTHONPATH=$SITE HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
cd $R/hp_A/hp
T0=$(date +%s)
while :; do
  L=$(sysctl -n vm.loadavg | awk '{print $2}')
  awk -v l=$L 'BEGIN{exit !(l<2)}' && break
  [ $(( $(date +%s) - T0 )) -gt 7200 ] && { echo "load stayed above 2 for 2 h" > $OUT/check_exit.txt; exit 3; }
  sleep 20
done
$PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/hash_site.txt 2>&1
run() {  # run <name> <outfile|-> cmd...
  local n=$1 f=$2; shift 2
  local t0=$(date +%s)
  { echo "# $(date -u '+%F %H:%M:%S') UTC $V load $(sysctl -n vm.loadavg): $*"; } > $OUT/$n.log
  if [ "$f" != - ]; then nice -n 10 "$@" > $OUT/$f 2>> $OUT/$n.log; else nice -n 10 "$@" >> $OUT/$n.log 2>&1; fi
  local rc=$?
  echo "exit $rc" >> $OUT/$n.log
  echo "$(date -u +%H:%M:%S) $V $n exit $rc $(( $(date +%s) - t0 )) s" | tee -a $OUT/check.log
}
run hash_D1291 - $PY -X faulthandler $R/hash_s.py $OUT/hash_D1291.json $S1291 --threads 4 --jac full --variant $V
run hash_D6666 - $PY -X faulthandler $R/hash_s.py $OUT/hash_D6666.json $S6666 --threads 4 --jac cols --variant $V
run octo_ST octo_ST.txt $PY -X faulthandler octo_hashes.py $RAW $ST --threads 4 --N 6
run octo_ST2 octo_ST2.txt $PY -X faulthandler octo_hashes.py $RAW $ST2 --threads 4 --N 6
[ $V = base ] && run octo_ST_mutate octo_ST_mutate.txt $PY -X faulthandler octo_hashes.py $RAW $ST --threads 4 --N 6 --mutate_dz 1
run jet_by_order - $PY -X faulthandler jet_by_order_check.py $RAW $ST --threads 4 --N 6
echo "$(date -u +%H:%M:%S) $V checks done" | tee -a $OUT/check.log
exit
}
