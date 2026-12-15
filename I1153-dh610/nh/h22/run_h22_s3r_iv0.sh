#!/bin/bash
# #1153 h22, t5's test (iv0) (hc 15 Dec 2026): test (iv)'s build of W9 (D 3.010625, M 320) again with --hold_k 0 (the plain cubic), everything else as run_h22_s3p_iv.sh. One thread, nice 19, state 0 only.
# Bars (t5, written first): below 6e-4 the walk builds with --hold_k 0 at M 320; above 1e-3 it keeps --hold_k 60; between, --hold_k 60.
# systemd-run --user --unit=i1153h22s bash $H/run_h22_s3r_iv0.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
H=${H7:-$LIVE/I1153-dh610/nh/h22}
R=$LIVE-push/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1153/bin/python3
D=3.010625
P=$H/D${D}iv0; t=h${D//./}iv0
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
W7=$R/W7/nh3106875h22w_D3.010687_M320.npz; W6=$R/W6/nh31071875h22w_D3.010719_M320.npz
W5=$R/W5/nh31075h22w_D3.010750_M320.npz; W4=$R/W4/nh31078125h22w_D3.010781_M320.npz; W9=$R/W9/nh310625h22w_D3.010625_M320.npz
for z in $W7 $W6 $W5 $W4 $W9; do [ -f $z ] || { log "iv0: no state $z"; exit 3; }; done
mkdir -p $P
[ -e $P/README.md ] || cat > $P/README.md <<EOF2
# I1153-dh610/nh/h22/D${D}iv0: test (iv0), W9's start (D $D, M 320) built from mm5's W7, W6, W5, W4 with --hold_k 0 (state 0 only)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 15 Dec 2026).
Test (iv) again (D${D}iv, 1.283e-3 at the horizon block with --hold_k 60), --hold_k 0: the plain cubic. Only state 0's |F| and its residual by block are read, then iv_truth_b4.py and hold_split_b4.py against W9's converged state. Script run_h22_s3r_iv0.sh. Forecast and scoring desk_h22.md.
EOF2
log "D $D iv0 build start (hold_k 0), 1 thread nice 19"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 $PY -I -u $HOME/Source/scratch1153/build_ctl_b4.py --ctl cubic \
  --build $P $W7 $W6 $W5 $D --tag ${t}q --threads 1 --delta0 quad --hold_k 0 --z4 $W4 --refs $LIVE-push > $P/${t}q_build.out 2>&1
rc=$?
log "D $D iv0 build rc $rc: $(grep -h 'kernel on the new chart' $P/${t}q_build.out | cut -c1-200)"
B=($P/${t}qs_D*_M320.npz)
if [ -e "${B[0]}" ]; then
  $PY -I $H/iv_truth_b4.py ${B[0]} $W9 $W7 > $P/${t}q_truth.out 2>&1
  $PY -I $H/hold_split_b4.py ${B[0]} $W9 $W7 > $P/${t}q_holdsplit.out 2>&1
fi
log "D $D iv0 end"
