#!/bin/bash
# #1302 stage 3's walk extension on dh610 (README.md, "Extension W91-W102"): the same walk_s3.py run as walk.sh with
# --k_end 247; it skips the 24 points that passed and walks W91-W102.
set -u
R=/home/nathan/Source/raw-1302
O=$R/I1302-dh610/stage3
H=$R/I1153-mm5/frontier/h22
C=/home/nathan/Source/t5-1302s3/hp     # worktree of main at 19c03597
PY=/home/nathan/Source/venv-prab-L/bin/python
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" | tee -a $O/walk/walk_sh.log; }
cd $C || exit 1
[ -e $O/walk/STOP ] && { log "STOP: walk/STOP exists"; exit 1; }
log "extension W91-W102: code $(git -C $C rev-parse --short=9 HEAD), kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)')"
$PY i1302/walk_s3.py --seed $O/seed --out $O/walk --k_end 247 --lanes 2 --threads 9 --cap_h 10 \
  --uniform $H/W66_r5/nh30884375h22wr_D3.008844_M320.json,$H/W65_r5/nh308875h22wr_D3.008875_M320.json,$H/W64/nh30890625h22w_D3.008906_M320.json \
  >> $O/walk/driver.out 2>&1
log "walk_s3.py rc $?"
