#!/bin/bash
# hash_all.sh <base|A|B> [states]: hash_s.py at D 1291 (h31, ks 2354; full qd Jacobian) and D 6666 (h23, ks 7300; Jacobian
# column subset) with one kernel; nice 10, 4 threads (#1122). states: "D1291 D6666" (default), or one of them.
{
V=$1
R=$HOME/Source/i1122
RAW=$HOME/Source/choptuik-large-d-raw
OUT=$R/out_$V
mkdir -p $OUT
if [ $V = base ]; then SITE=$HOME/Source/fastmul7-site; else SITE=$R/site_$V; fi
export PYTHONPATH=$SITE HP_DIR=$R/hp_A/hp OPENBLAS_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1
PY=$HOME/venv-314/bin/python
cd $R/hp_A/hp
$PY -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" > $OUT/hash_site.txt 2>&1
S6666=$RAW/I1098-mm5/ladder/D20000/start/src/release_ls_h23_D6666.0000.npz
S1291=$RAW/I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz
for p in "D1291 $S1291 full" "D6666 $S6666 cols"; do
  set -- $p
  case " ${2:-} " in *) ;; esac
  case " ${STATES:-D1291 D6666} " in *" $1 "*) ;; *) continue;; esac
  echo "# $(date -u '+%F %H:%M:%S') UTC $V $1 load $(sysctl -n vm.loadavg)" >> $OUT/hash.log
  nice -n 10 $PY -X faulthandler $R/hash_s.py $OUT/hash_$1.json $2 --threads 4 --jac $3 --variant $V >> $OUT/hash_$1.log 2>&1
  echo "$(date -u +%H:%M:%S) $V $1 exit $?" | tee -a $OUT/hash.log
done
exit
}
