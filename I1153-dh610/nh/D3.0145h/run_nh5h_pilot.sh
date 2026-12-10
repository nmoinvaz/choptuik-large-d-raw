#!/bin/bash
# #1153 D 3.0145 (t5, 10 Dec 14:33 UTC, H0 predictor): the pilot from the built start under the order's rules, then the last-D replan.
# systemd-run --user --unit=i1153nh5h bash run_nh5h_pilot.sh
# Pilot: --floor_cut 1.5 (a first call that cuts |F| by under 1.5 stops it), --min_cut 0 (the guard below applies the cut rule from call 2),
# --gate_calls 3 --gate_F 1e-3, below 1e-20 the pilot's own floor rule. Guard, per new call k >= 2 with |F_k| >= 1e-20: stop if
# |F_(k-1)| < 2 |F_k|, or if c_k = F_k / F_(k-1)^2 exceeds 10 c_1. Hard stop 6 h after the pilot's start.
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.0145h
PY=$HOME/Source/venv-1153/bin/python3
L=$O/nh3145h_D3.0145_M320.log
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC pilot start, rev $(git rev-parse --short=8 HEAD), threads 10, hard stop in 21600 s" >> $O/pilot.out
timeout 21600 nice -n 10 $PY -u i1153/pilot.py $O/nh3145hs_D3.0145_M320.npz $O --it_max 8 --tag nh3145h --threads 10 --start_max 0.4 \
  --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 1.5 >> $O/pilot.out 2>&1 &
P=$!
seen=0
while kill -0 $P 2>/dev/null; do
  sleep 5
  [ -e $L ] || continue
  n=$(grep -c "^[0-9:]* state [0-9]*:" $L)
  if [ "$n" -gt "$seen" ]; then
    seen=$n
    msg=$(grep "^[0-9:]* state [0-9]*:" $L | awk '{print $5}' | python3 -c "
import sys
F=[float(x) for x in sys.stdin.read().split()]
k=len(F)-1
if k>=2 and F[k]>=1e-20:
    c=[F[j]/F[j-1]**2 for j in range(1,k+1)]
    if F[k-1]<2*F[k]: print(f'call {k} cut |F| {F[k-1]:.3e} -> {F[k]:.3e} by less than 2')
    elif c[-1]>10*c[0]: print(f'call {k}: c = {c[-1]:.3g} above 10 x c_1 = {10*c[0]:.3g} (|F| {F[k-1]:.3e} -> {F[k]:.3e})')
")
    if [ -n "$msg" ]; then
      echo "$(date -u '+%F %T') UTC guard: $msg: stop" >> $O/pilot.out
      kill $P; break
    fi
  fi
done
wait $P; rc=$?
echo "$(date -u '+%F %T') UTC pilot end rc $rc" >> $O/pilot.out
[ -e $O/nh3145h_D3.0145_M320.json ] && grep -q '"converged": true' $O/nh3145h_D3.0145_M320.json || exit $rc
echo "$(date -u '+%F %T') UTC last-D replan start" >> $O/replan.out
timeout 7200 nice -n 10 $PY -u i1153/pilot.py $O/nh3145h_D3.0145_M320.npz $O --replan --tag nh3145hr --threads 10 >> $O/replan.out 2>&1
echo "$(date -u '+%F %T') UTC replan rc $?" >> $O/replan.out
