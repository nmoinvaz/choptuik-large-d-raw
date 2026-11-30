#!/bin/bash
# hash_bp.sh VARIANT: hash_s.py at D 6666 (Jacobian columns) and then D 1291 (full qd Jacobian) with one hp build, as the
# mm5 and Air runs did (#1122); output raw/I1122-dh370/hash_<V>/. 4 threads, nice 10.
{
V=$1
R=$HOME/Source/i1122
RAW=$R/raw
OUT=$RAW/I1122-dh370/hash_$V
mkdir -p $OUT
export PYTHONPATH=$R/site_$V HP_DIR=$R/hp_$V/hp OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
PY=$R/venv/bin/python
cd $R/hp_$V/hp
$PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/site.txt 2>&1
for p in "D6666 $RAW/I1098-dh610/ladder/D6666/tail_y/release_ls_h23_D6666.0000.npz cols" "D1291 $RAW/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz full"; do
  set -- $p
  echo "# $(date -u '+%F %H:%M:%S') UTC $V $1 load $(cut -d' ' -f1-3 /proc/loadavg)" >> $OUT/hash.log
  nice -n 10 $PY -X faulthandler $R/hash_s.py $OUT/hash_$1.json $2 --threads 4 --jac $3 --variant $V >> $OUT/hash_$1.log 2>&1
  echo "$(date -u +%H:%M:%S) $V $1 exit $?" | tee -a $OUT/hash.log
done
exit
}
