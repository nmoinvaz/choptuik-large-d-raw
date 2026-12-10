#!/bin/bash
# #1153: resume D 3.0155's pilot from its call-3 checkpoint (t5's order, 10 Dec 05:00 UTC). Run as:
#   systemd-run --user --unit=i1153m3155r -p MemoryAccounting=yes bash resume3155.sh
# --floor_cut 2 only so that the resume does not re-apply the 10x rule to the recorded call 3 (cut 2.05); the 10x rule for each
# new call is applied here: a call k >= 4 that cuts |F| by less than 10 with |F| >= 1e-20 stops the pilot, whose checkpoint then
# holds the state after call k. --it_max 8 = five more calls. Hard stop at 14:30 UTC.
set -u
R=/home/nathan/Source/choptuik-large-d-raw/I1153-dh610/m317
O=$R/D3.0155
PY=$HOME/Source/venv-1153/bin/python3
left=$(( $(date -u -d '2026-12-10 14:30' +%s) - $(date -u +%s) ))
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%F %T') UTC resume, rev $(git rev-parse --short=8 HEAD), threads 10, cap left $left s" >> $O/resume.out
timeout $left nice -n 10 $PY -u i1153/pilot.py $O/m317s_D3.0155_M320.npz $O --it_max 8 --tag m317 --threads 10 --start_max 0.4 \
  --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-20 --floor_cut 2 >> $O/resume.out 2>&1 &
P=$!
seen=0
while kill -0 $P 2>/dev/null; do
  sleep 5
  n=$(grep -c "^[0-9:]* state [0-9]*:" $O/m317_D3.0155_M320.log)
  if [ "$n" -gt "$seen" ]; then
    seen=$n
    read k Fk Fp <<< "$(grep "^[0-9:]* state [0-9]*:" $O/m317_D3.0155_M320.log | tail -n 2 | awk '{k=$3; sub(":","",k); F[NR]=$5} END {print k, F[2], F[1]}')"
    if [ "$k" -ge 4 ] && python3 -c "import sys; k,f,p=float('$Fk'),float('$Fk'),float('$Fp'); sys.exit(0 if (f>=1e-20 and p<10*f) else 1)"; then
      echo "$(date -u '+%F %T') UTC guard: call $k cut |F| $Fp -> $Fk by less than 10: stop" >> $O/resume.out
      kill $P; break
    fi
  fi
done
wait $P
echo "$(date -u '+%F %T') UTC resume end rc $?" >> $O/resume.out
