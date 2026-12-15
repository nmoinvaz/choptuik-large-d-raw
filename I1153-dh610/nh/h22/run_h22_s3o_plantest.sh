#!/bin/bash
# #1153 h22: the three residual evaluations of plan_test_b3.py (own, new, coarse), in parallel, one thread each, nice 19, beside call 2 of D3.0145f and the control builds.
# systemd-run --user --unit=i1153h22p bash $H/run_h22_s3o_plantest.sh
H=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22
PY=$HOME/Source/venv-1153/bin/python3
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
for m in own new coarse; do
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 $PY -I -u $HOME/Source/scratch1153/plan_test_b3.py $m $H/D3.0145p/plan_$m.json --threads 1 > $H/D3.0145p/plan_$m.out 2>&1 &
done
wait
log "plan test: $(cat $H/D3.0145p/plan_*.out | tr '\n' ' ' | cut -c1-400)"
