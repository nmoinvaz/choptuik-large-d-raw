#!/bin/bash
# #1153 h22, t5's test (hc 14 Dec 2026, after the desk answer): D 3.0145 built from the 3.01475f floor state and the node_half'd 3.0155, 3.0160, 3.0170
# (one floor state), state 0's residual only, no pilot call. Beside call 2 of D3.0145f, nice 19 and one thread, so it changes nothing in that run. Bars written
# before the run: state 0 |F| below 7e-4 favours the frozen-floor-error model (5e-4), above 9e-4 the distance-product scaling (1.1e-3), between no verdict.
# No sign and zero controls: the same code (rev fcf6368e) failed them at D3.0145f's build, and the test reads |F| only.
# systemd-run --user --unit=i1153h22t bash run_h22_s3k_test3.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
H=${H7:-$LIVE/I1153-dh610/nh/h22}
PY=$HOME/Source/venv-1153/bin/python3
D=${D:-3.0145}
P=$H/D${D}t
t=h${D//./}t
log() { echo "$(date -u '+%F %T') UTC $*" >> $H/run.out; }
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
ZS=($H/D3.01475f/cj301475fh22_D3.014750_M384_fail.npz $H/conv/cj30155h22c_D3.0155_M384.npz $H/conv/cj30160h22c_D3.0160_M384.npz $H/conv/cj30170h22c_D3.0170_M384.npz)
for z in "${ZS[@]}"; do [ -f $z ] || { log "test3: no state $z"; exit 3; }; done
mkdir -p $P
[ -e $P/README.md ] || cat > $P/README.md <<EOF2
# I1153-dh610/nh/h22/D${D}t: the test build at D $D from 3.01475f, 3.0155, 3.0160, 3.0170 (state 0 only)

Machine: dh610. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153. Order of the coordinator t5 (hc 14 Dec 2026).
Cubic through the 3.01475f floor state and the node_half'd converged 3.0155, 3.0160 (z3) and 3.0170 (z4), march_rn.py --build --delta0 quad --hold_k 60, one thread, nice 19,
beside call 2 of D3.0145f. Only the build's own state 0 |F| (the kernel on the new chart) is read; no pilot call. Floor model 5e-4, distance-product scaling 1.1e-3,
bars 7e-4 and 9e-4. Script run_h22_s3k_test3.sh. Forecast and scoring desk_h22.md.
EOF2
log "D $D test3 build start, 1 thread nice 19, from ${ZS[*]##*/}"
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 nice -n 19 $PY -u i1153/march_rn.py --build $P ${ZS[0]} ${ZS[1]} ${ZS[2]} $D --tag ${t}q --threads 1 \
  --delta0 quad --hold_k 60 --z4 ${ZS[3]} --refs $LIVE-push > $P/${t}q_build.out 2>&1
rc=$?
log "D $D test3 build rc $rc: $(grep -h 'kernel on the new chart' $P/${t}q_build.out | cut -c1-150)"
