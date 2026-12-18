#!/bin/bash
# #1302 stage 2 on dh610: W56 on rechart.py's smooth chart, solved by pilot.py on the uniform grid at M 320 (U320, its
# valley replanned for the new chart) and on the stretched grid (arctan s0 1.94, L 0.42) at M' 256 and 320 (A256,
# A320), then scored by hp/i1302/stage2_score.py (bars fixed before this run; see the issue).
# Order: wait until the #1301 bench's process (BENCH_PID) has exited, so its timing is undisturbed; check the inputs'
# sha256; one smoke call (pilot.py --it_max 0 on A256, 4 threads), whose |F| must match the Mac's 3.96e-01; then the
# three solves in parallel, 6 threads each, nice 10, each capped at CAP_H hours (timeout; a rerun resumes from its
# checkpoint); then the score. Every step logs to stage2.log.
set -u
R=/home/nathan/Source/raw-1302          # sparse worktree of the raw clone: the live folder
O=$R/I1302-dh610/stage2
IN=$R/I1302-mac/stage1
C=/home/nathan/Source/t5-1302/hp        # worktree of main at the kit's commit
PY=/home/nathan/Source/venv-prab-M/bin/python
BENCH_PID=${BENCH_PID:-3383423}; CAP_H=${CAP_H:-12}; THR=${THR:-6}
FLAGS="--tol 1e-26 --it_max 8 --chord_from 1e-5 --chord_max 30 --gate_calls 3 --gate_F 1e-3"
mkdir -p $O
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/stage2.log; }
log "waiting for the bench (pid $BENCH_PID) to exit"
timeout 20h tail --pid=$BENCH_PID -f /dev/null
if kill -0 $BENCH_PID 2>/dev/null; then log "STOP: the bench is still running after 20 h"; exit 1; fi
log "bench gone; load $(cut -d' ' -f1-3 /proc/loadavg)"
cd $IN || exit 1
sha256sum -c - <<'SUMS' >> $O/stage2.log 2>&1 || { log "STOP: input sha256 mismatch"; exit 1; }
a6ac42adc9ab32f36b1bb82faec5013b14bcbb99eaab844b47d69a38f256a55c  W56r_D3.009156_M320.npz
ae29335bb7fa2a50ce0f2bf92e5c6d8c0eb663f5eb43f786057bff7b2b9a10db  A256_D3.009156_M256.npz
3aacfddac80f128cc5bb5cb662bb2db6933fdb290a67646d3647601422da2ed7  A320_D3.009156_M320.npz
SUMS
cd $C || exit 1
log "kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)'), code $(git -C $C rev-parse --short=9 HEAD)"
mkdir -p $O/smoke
nice -n 10 $PY i1153/pilot.py $IN/A256_D3.009156_M256.npz $O/smoke --threads 4 --it_max 0 --tag smoke_A256 > $O/smoke/A256.out 2>&1
F=$(grep -o 'state 0: |F| [0-9.e+-]*' $O/smoke/A256.out | awk '{print $4}')
log "smoke A256: state 0 |F| ${F:-none} (the Mac: 3.96e-01)"
[ "$F" = "3.96e-01" ] || { log "STOP: the smoke's |F| differs from the Mac's"; exit 1; }
run() {  # tag start extra
  log "start $1"
  nice -n 10 timeout ${CAP_H}h $PY i1153/pilot.py $IN/$2 $O --threads $THR $FLAGS --tag $1 $3 > $O/$1.out 2>&1
  log "end $1 rc $?"
}
run u320w56 W56r_D3.009156_M320.npz --replan &
run a320w56 A320_D3.009156_M320.npz "" &
run a256w56 A256_D3.009156_M256.npz "" &
wait
$PY i1302/stage2_score.py --u320 $O/u320w56_D3.009156_M320.json --a256 $O/a256w56_D3.009156_M256.json \
  --a320 $O/a320w56_D3.009156_M320.json --csv $O/stretched_w56.csv > $O/verdict.txt 2>&1
log "score rc $?: $(tail -1 $O/verdict.txt)"
