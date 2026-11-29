#!/bin/bash
# octo_all.sh <base|A|B>: the octo-double kernel's hashes at M 32 (octo_hashes.py: residual_o, jacobian_o with one and two
# tangents, newton_o, series_o to order 6) at the two stored states, and jet_by_order_check, with one kernel (#1122).
# base also writes the control (--mutate_dz 1: one ulp in the step; its lines must differ). A and B wait for their build.
# The states are the raw repository's blobs from git show, in raw_extra/ (the shared clone's tree is not touched).
{
V=$1
R=$HOME/Source/i1122
OUT=$R/out_$V
RAWX=$R/raw_extra
ST=I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz
ST2=I608-dh610/restart4_d6/anm_pin3_D253.3382.npz
PY=$HOME/venv-314/bin/python
mkdir -p $OUT
if [ $V = base ]; then SITE=$HOME/Source/fastmul7-site; else
  while [ ! -f $R/out_$V/exit.txt ]; do sleep 30; done
  [ "$(cat $R/out_$V/exit.txt)" = "exit 0" ] || exit 1
  SITE=$R/site_$V
fi
export PYTHONPATH=$SITE HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $R/hp_A/hp
run() {  # run <name> <outfile|-> cmd...
  local n=$1 f=$2; shift 2
  local t0=$(date +%s)
  { echo "# $(date -u '+%F %H:%M:%S') UTC $V: $*"; } > $OUT/$n.log
  if [ "$f" != - ]; then nice -n 10 "$@" > $OUT/$f 2>> $OUT/$n.log; else nice -n 10 "$@" >> $OUT/$n.log 2>&1; fi
  local rc=$?
  echo "exit $rc" >> $OUT/$n.log
  echo "$(date -u +%H:%M:%S) $V $n exit $rc $(( $(date +%s) - t0 )) s" >> $OUT/octo.log
}
$PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/octo_site.txt 2>&1
run octo_ST octo_ST.txt $PY -X faulthandler octo_hashes.py $RAWX $ST --threads 4 --N 6
run octo_ST2 octo_ST2.txt $PY -X faulthandler octo_hashes.py $RAWX $ST2 --threads 4 --N 6
[ $V = base ] && run octo_ST_mutate octo_ST_mutate.txt $PY -X faulthandler octo_hashes.py $RAWX $ST --threads 4 --N 6 --mutate_dz 1
run jet_by_order - $PY -X faulthandler jet_by_order_check.py $RAWX $ST --threads 4 --N 6
echo "$(date -u +%H:%M:%S) $V octo done" >> $OUT/octo.log
exit
}
