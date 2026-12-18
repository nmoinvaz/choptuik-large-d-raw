#!/bin/bash
# #1302 stage 3, the seed on dh610: W66 (the walk's lowest point, uniform M 320) given rechart.py's smooth chart and put on
# the stretched grid (arctan s0 1.94, L 0.42, stage 2's map) at M' 256, 320 and 384, each solved by pilot.py, then scored
# by hp/i1302/seed_score.py (bars in stage3/README.md, written before this run). Waits for #360's kit (WAIT_PID) to exit.
# Every step logs to seed.log; any failed gate stops the run.
set -u
R=/home/nathan/Source/raw-1302          # sparse worktree of the raw clone: the live folder
O=$R/I1302-dh610/stage3/seed
W=$R/I1153-mm5/frontier/h22/W66_r5/nh30884375h22wr_D3.008844_M320
C=/home/nathan/Source/t5-1302s3/hp     # worktree of main at 34bab131
PY=/home/nathan/Source/venv-prab-L/bin/python
WAIT_PID=${WAIT_PID:-3458579}; CAP_H=${CAP_H:-14}; THR=${THR:-6}
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
G=1.94:0.42:256,1.94:0.42:320,1.94:0.42:384
mkdir -p $O/smoke
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/seed.log; }
log "waiting for pid $WAIT_PID (#360's kit) to exit"
timeout 8h tail --pid=$WAIT_PID -f /dev/null
if kill -0 $WAIT_PID 2>/dev/null; then log "STOP: pid $WAIT_PID still running after 8 h"; exit 1; fi
log "pid gone; load $(cut -d' ' -f1-3 /proc/loadavg)"
echo "c44820ac6ae2c656b62377877a0345fcaa7ab02c99bf2e7ef7399a087c6c8281  $W.npz" | sha256sum -c - >> $O/seed.log 2>&1 \
  || { log "STOP: W66's sha256 differs"; exit 1; }
cd $C || exit 1
log "kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'), code $(git -C $C rev-parse --short=9 HEAD)"
nice -n 10 $PY i1302/rechart.py $W.npz $O/W66r_D3.008844_M320.npz --taper 10 --grids $G --threads 4 > $O/rechart.out 2>&1
rc=$?; log "rechart rc $rc: $(grep -E '^(ok|FAIL)   R1' $O/rechart.out)"; [ $rc = 0 ] || { log "STOP: rechart"; exit 1; }
for M in 256 320 384; do
  nice -n 10 $PY i1302/map_start.py $O/W66r_D3.008844_M320.npz $O/A${M}_D3.008844_M${M}.npz --M $M --L 0.42 --s0 1.94 \
    --threads 4 > $O/map_start_$M.out 2>&1
  rc=$?; log "map_start M' $M rc $rc"; [ $rc = 0 ] || { log "STOP: map_start M' $M"; exit 1; }
done
nice -n 10 $PY i1153/pilot.py $O/A320_D3.008844_M320.npz $O/smoke --threads 4 --it_max 0 --tag smoke_A320 > $O/smoke/A320.out 2>&1
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/A320.out | awk '{print $4}')
log "smoke A320: state 0 |F| ${F:-none} (W56's A320: 2.65e-01; bar: finite, below 1)"
$PY -c "import sys, math; f = float('${F:-nan}'); sys.exit(0 if math.isfinite(f) and f < 1 else 1)" || { log "STOP: smoke"; exit 1; }
run() {  # tag M
  log "start $1"
  nice -n 10 timeout ${CAP_H}h $PY i1153/pilot.py $O/A$2_D3.008844_M$2.npz $O --threads $THR $FLAGS --tag $1 > $O/$1.out 2>&1
  log "end $1 rc $?"
}
run a256w66 256 &
run a320w66 320 &
run a384w66 384 &
wait
$PY i1302/seed_score.py --a256 $O/a256w66_D3.008844_M256.json --a320 $O/a320w66_D3.008844_M320.json \
  --a384 $O/a384w66_D3.008844_M384.json --uniform $W.json --csv $O/seed_w66.csv > $O/verdict.txt 2>&1
log "score rc $?: $(tail -1 $O/verdict.txt)"
