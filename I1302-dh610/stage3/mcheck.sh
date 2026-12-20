#!/bin/bash
# #1302 stage 3's M' check at W102 (README.md, "M' check at W102", written before this run): W102's converged M' 320
# state resampled to M' 256 and 384 on the same map (i1153/resample_tilted.py), each solved by pilot.py with the walk's
# flags, scored by i1302/seed_score.py with W102's own record as M' 320. Any failed gate stops the run.
set -u
R=/home/nathan/Source/raw-1302          # sparse worktree of the raw clone: the live folder
L=$R/I1302-dh610/stage3/walk
O=$R/I1302-dh610/stage3/mcheck
C=/home/nathan/Source/t5-1302mc/hp      # worktree of main at 6cbb25ae
PY=/home/nathan/Source/venv-prab-L/bin/python
WAIT_PID=${WAIT_PID:?}; CAP_H=${CAP_H:-14}
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/mcheck.log; }
log "waiting for pid $WAIT_PID (the walk) to exit"
timeout 8h tail --pid=$WAIT_PID -f /dev/null
if kill -0 $WAIT_PID 2>/dev/null; then log "STOP: pid $WAIT_PID still running after 8 h"; exit 1; fi
[ -e $L/STOP ] && { log "STOP: walk/STOP exists"; exit 1; }
grep -q 'point 247 (W102): PASS' $L/walk.log || { log "STOP: no W102 PASS line in walk.log"; exit 1; }
W=$(ls $L/w102s3_D*_M320.npz | head -1); W=${W%.npz}
[ -s $W.npz ] && [ -s $W.json ] || { log "STOP: W102's state or record is missing"; exit 1; }
DS=${W##*_D}; DS=${DS%_M320}
log "W102 $W.npz sha256 $(sha256sum $W.npz | cut -c1-64); load $(cut -d' ' -f1-3 /proc/loadavg)"
cd $C || exit 1
log "kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'), code $(git -C $C rev-parse --short=9 HEAD)"
for M in 256 384; do
  nice -n 10 $PY i1153/resample_tilted.py $W.npz $O/R${M}_D${DS}_M${M}.npz --M $M > $O/resample_$M.out 2>&1
  rc=$?; log "resample M' $M rc $rc: $(grep -c '^R[123]: pass' $O/resample_$M.out) of 3 gates pass"
  [ $rc = 0 ] || { log "STOP: resample M' $M"; exit 1; }
done
run() {  # tag M threads
  log "start $1"
  nice -n 10 timeout ${CAP_H}h $PY i1153/pilot.py $O/R$2_D${DS}_M$2.npz $O --threads $3 $FLAGS --tag $1 > $O/$1.out 2>&1
  log "end $1 rc $?"
}
run m256w102 256 8 &
run m384w102 384 10 &
wait
$PY i1302/seed_score.py --a256 $O/m256w102_D${DS}_M256.json --a320 $W.json --a384 $O/m384w102_D${DS}_M384.json \
  --csv $O/mcheck_w102.csv > $O/verdict.txt 2>&1
log "score rc $?: $(tail -1 $O/verdict.txt)"
