#!/bin/bash
# #1153 h22, t5's test (iv) (hc 15 Dec 2026): W9's start (D 3.010625, M 320, 22 nodes) built by march_rn.py --build (through build_ctl_b4.py --ctl cubic, which only adds the residual table)
# from mm5's converged walk states W7, W6, W5, W4 (D 3.0106875, 3.01071875, 3.01075, 3.01078125; raw I1153-mm5/frontier/h22, the *_M320.npz), the same cubic, --delta0 quad, --hold_k 60 as the
# 3.0145 builds; one thread, nice 19, build and state 0 only. W9's own state 0 in the walk (a copy two steps up, Delta extrapolated) had max|F| 4.05e-2. Bars written before the run:
# below 4e-3 the walk should build its starts (a call saved per point); 4e-3 to 2e-2 no verdict; above 2e-2 the copy is as good at this distance. If march_rn.py refuses the M 320 states, stop and say why.
# Afterwards iv_truth_b4.py compares the built state with W9's converged state, block of unknowns by block.
# systemd-run --user --unit=i1153h22q bash $H/run_h22_s3p_iv.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
H=${H7:-$LIVE/I1153-dh610/nh/h22}
R=$LIVE-push/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1153/bin/python3
D=3.010625
P=$H/D${D}iv; t=h${D//./}iv
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
W7=$R/W7/nh3106875h22w_D3.010687_M320.npz; W6=$R/W6/nh31071875h22w_D3.010719_M320.npz
W5=$R/W5/nh31075h22w_D3.010750_M320.npz; W4=$R/W4/nh31078125h22w_D3.010781_M320.npz; W9=$R/W9/nh310625h22w_D3.010625_M320.npz
for z in $W7 $W6 $W5 $W4 $W9; do [ -f $z ] || { log "iv: no state $z"; exit 3; }; done
mkdir -p $P
[ -e $P/README.md ] || cat > $P/README.md <<EOF2
# I1153-dh610/nh/h22/D${D}iv: test (iv), W9's start (D $D, M 320) built from mm5's W7, W6, W5, W4 (state 0 only)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 15 Dec 2026).
march_rn.py --build (through build_ctl_b4.py --ctl cubic) from W7, W6, W5, W4 of I1153-mm5/frontier/h22 (D 3.0106875, 3.01071875, 3.01075, 3.01078125), --delta0 quad --hold_k 60, one thread, nice 19.
Only state 0's |F| and its residual by block are read, then iv_truth_b4.py against W9's converged state. mm5's W9 walk start had max|F| 4.05e-2. Script run_h22_s3p_iv.sh. Forecast and scoring desk_h22.md.
EOF2
log "D $D iv build start, 1 thread nice 19"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 $PY -I -u $HOME/Source/scratch1153/build_ctl_b4.py --ctl cubic \
  --build $P $W7 $W6 $W5 $D --tag ${t}q --threads 1 --delta0 quad --hold_k 60 --z4 $W4 --refs $LIVE-push > $P/${t}q_build.out 2>&1
rc=$?
log "D $D iv build rc $rc: $(grep -h 'kernel on the new chart' $P/${t}q_build.out | cut -c1-200)"
B=($P/${t}qs_D*_M320.npz)
[ -e "${B[0]}" ] && $PY -I $H/iv_truth_b4.py ${B[0]} $W9 $W7 > $P/${t}q_truth.out 2>&1
log "D $D iv end"
