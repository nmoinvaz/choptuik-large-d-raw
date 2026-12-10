#!/bin/bash
# #1153: resume D 3.0150's pilot (nh states) from its call-1 checkpoint (t5, 10 Dec 11:42 UTC). systemd-run --user --unit=i1153nh4r bash run_nh4_resume.sh
# Pilot --floor_cut 1.5 only so that the resume does not re-apply the 10x rule to the recorded call 1 (cut 1.7). The stop rules of
# desk_nh.md are applied here to each new call k >= 2 with |F| >= 1e-20: a cut under 2, or c_k = F_k / F_(k-1)^2 above 1170.
# --it_max 8 = seven more calls. Hard stop 14:30 UTC.
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.015
PY=$HOME/Source/venv-1153/bin/python3
L=$O/nh3150_D3.0150_M320.log
left=$(( $(date -u -d '2026-12-10 14:30' +%s) - $(date -u +%s) ))
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
echo "$(date -u '+%F %T') UTC resume, rev $(git rev-parse --short=8 HEAD), threads 10, cap left $left s" >> $O/resume.out
timeout $left nice -n 10 $PY -u i1153/pilot.py $O/nh3150s_D3.0150_M320.npz $O --it_max 8 --tag nh3150 --threads 10 --start_max 0.4 \
  --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 1.5 >> $O/resume.out 2>&1 &
P=$!
seen=1
while kill -0 $P 2>/dev/null; do
  sleep 5
  n=$(grep -c "^[0-9:]* state [0-9]*:" $L)
  if [ "$n" -gt "$seen" ]; then
    seen=$n
    msg=$(grep "^[0-9:]* state [0-9]*:" $L | tail -n 2 | awk '{k=$3; sub(":","",k); F[NR]=$5} END {print k, F[2], F[1]}' \
      | python3 -c "
import sys
k,f,p=sys.stdin.read().split(); k=int(k); f=float(f); p=float(p)
if k>=2 and f>=1e-20:
    if p<2*f: print(f'call {k} cut |F| {p:.3e} -> {f:.3e} by less than 2')
    elif f/(p*p)>1170: print(f'call {k}: c = {f/(p*p):.0f} above 1170 (|F| {p:.3e} -> {f:.3e})')
")
    if [ -n "$msg" ]; then
      echo "$(date -u '+%F %T') UTC guard: $msg: stop" >> $O/resume.out
      kill $P; break
    fi
  fi
done
wait $P
echo "$(date -u '+%F %T') UTC resume end rc $?" >> $O/resume.out
