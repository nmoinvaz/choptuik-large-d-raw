#!/bin/bash
# one pilot.py solve (tilted chart), dh610's flags (I1153-dh610/pilot/pilot_D3.043150_M384.log) plus --floor_dz 1e-12, tol 1e-28.
# resume of a stopped run_stage.sh run from OUT/*_ckpt.npz: same state, same flags; its own log run_resume.log (run.log is not touched); appends (>>) to stdout.log and mem.log; cap $CAP s
STATE=$1; OUT=$2; TAG=$3; shift 3
RAW=$HOME/Source/choptuik-large-d-raw/I1231-dh170d
W=$HOME/Source/choptuik-1231d; PY=$HOME/Source/venv-1231d/bin/python
mkdir -p $OUT; cd $W/hp/i1153 || exit 2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
echo "$(date -u '+%F %T') UTC RESUME start, main $(git -C $W rev-parse --short=9 HEAD), host $(hostname), flags: $*" >> $OUT/run_resume.log
( while pgrep -f "pilot.py $STATE" >/dev/null; do
    r=$(ps -eo rss,args | grep "pilot.py $STATE" | grep -v grep | grep -v timeout | awk '{s+=$1} END{printf "%.2f", s/1048576}')
    echo "$(date -u +%T) rss_gb $r" >> $OUT/mem.log
    if [ "$(echo "${r:-0} > 16" | bc)" = 1 ]; then pkill -f "pilot.py $STATE"; echo "$(date -u +%T) killed at 16 GB" >> $OUT/run_resume.log; fi
    sleep 30; done ) &
timeout ${CAP:-36000} nice -n 10 $PY -u pilot.py $STATE $OUT --threads 8 --tol 1e-28 --accept 1e-20 --floor_ratio 0.1 --tol_step 1e-30 \
  --hmax 0.05 --A 1.45e-3 --kappa 5.5 --floor_cut 10 --floor_dz 1e-12 --it_max 8 --tag $TAG "$@" >> $OUT/stdout.log 2>&1
RC=$?
echo "$(date -u '+%F %T') UTC end, rc $RC" >> $OUT/run_resume.log
touch $OUT/done
