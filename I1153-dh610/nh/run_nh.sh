#!/bin/bash
# #1153 steps 1 to 3 of t5's 10 Dec 08:23 UTC order. systemd-run --user --unit=i1153nh bash run_nh.sh
# A failed node_half check, a control that does not exit 1, or a pilot that does not converge ends the chain.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610
O=$R/nh
PY=$HOME/Source/venv-1153/bin/python3
T=10
cd $HOME/Source/choptuik-1153-nh/hp/i1153 || exit 1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC $*" >> $O/run.out; }
log "start, rev $(git rev-parse --short=8 HEAD), threads $T"
for D in 3.0155 3.016 3.017; do
  d4=$(printf '%.4f' $D)
  S=$R/m317/D$D/m317_D${D}_M320.npz
  [ $D = 3.016 ] && S=$R/m317/D3.016/m317_D3.0160_M320.npz
  [ $D = 3.017 ] && S=$R/m317/D3.017/m317_D3.0170_M320.npz
  N=$O/nhs_D${d4}_M320.npz
  if [ ! -e $N ]; then
    nice -n 10 $PY -u node_half.py $S $N --threads $T > $O/node_half_D$D.out 2>&1
    rc=$?; log "node_half $D rc $rc"
    [ $rc = 0 ] || { log "node_half check failed: chain ends"; exit 3; }
  fi
  if [ $D = 3.0155 ]; then
    for mu in shift lo; do
      [ -e $O/ctl_$mu.rc ] && continue
      nice -n 10 $PY -u node_half.py $S $O/ctl_$mu.npz --threads $T --mutate $mu > $O/ctl_$mu.out 2>&1
      rc=$?; echo $rc > $O/ctl_$mu.rc; log "control $mu rc $rc (must be 1)"
      [ $rc = 1 ] || { log "control $mu did not fail: chain ends"; exit 4; }
    done
  fi
  nice -n 10 $PY -u pilot.py $N $O --tag nh --threads $T > $O/pilot_D$D.out 2>&1
  rc=$?; log "pilot $D rc $rc"
  [ $rc = 0 ] || { log "pilot $D not converged: chain ends"; exit 5; }
done
log "steps 1 to 3 done"
