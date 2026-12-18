#!/bin/bash
# #1302 stage 3's walk on dh610 (README.md): waits for the seed's script (SEED_PID) to exit, goes on only on its verdict
# "seed PASS" or "seed FLOOR", then runs hp/i1302/walk_s3.py (two lanes, 9 threads each; each pilot.py at nice 10).
set -u
R=/home/nathan/Source/raw-1302
O=$R/I1302-dh610/stage3
H=$R/I1153-mm5/frontier/h22
C=/home/nathan/Source/t5-1302s3/hp     # worktree of main at 19c03597
PY=/home/nathan/Source/venv-prab-L/bin/python
SEED_PID=${SEED_PID:?set SEED_PID to the seed script pid}
mkdir -p $O/walk
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/walk/walk_sh.log; }
log "waiting for the seed (pid $SEED_PID) to exit"
timeout 40h tail --pid=$SEED_PID -f /dev/null
if kill -0 $SEED_PID 2>/dev/null; then log "STOP: the seed is still running after 40 h"; exit 1; fi
v=$(tail -1 $O/seed/verdict.txt 2>/dev/null)
case "$v" in
  "seed PASS"|"seed FLOOR") log "the seed's verdict: $v" ;;
  *) log "STOP: the seed's verdict is '${v:-none}'"; exit 1 ;;
esac
cd $C || exit 1
log "code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)')"
$PY i1302/walk_s3.py --seed $O/seed --out $O/walk --k_end 259 --lanes 2 --threads 9 --cap_h 10 \
  --uniform $H/W66_r5/nh30884375h22wr_D3.008844_M320.json,$H/W65_r5/nh308875h22wr_D3.008875_M320.json,$H/W64/nh30890625h22w_D3.008906_M320.json \
  >> $O/walk/driver.out 2>&1
log "walk_s3.py rc $?"
