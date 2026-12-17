#!/bin/bash
# plan-size probes for D5b: pilot --replan on D4's state at several --tol_step, killed at the "replan at the state" line.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22; D=$H/chart2/diag_m435; O=$D/D5
START=$D/D4/diagD4_D3.009094_M320.npz
PJO=$HOME/Source/i1274-scratch/pjo_d.sh
for TS in "$@"; do
  T=probe$TS; mkdir -p "$O/$T"
  echo "$(date -u '+%H:%M:%S') probe $T start" >> "$O/probe.log"
  ( NICE=10 bash $PJO "$O/$T.out" "$START" "$O/$T" --tag $T --threads 4 --tol 1e-26 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --it_max 8 --chord_from 1e-5 --chord_max 30 --replan --tol_step $TS --hmax 0.05 > /dev/null 2>&1 & )
done
for TS in "$@"; do
  T=probe$TS
  wait-arriba log "$O/$T.out" -p "replan at the state|Traceback|Error" --timeout 6m --existing > /dev/null 2>&1
  echo "$(date -u '+%H:%M:%S') probe $T: $(grep -h 'replan at the state' "$O/$T.out" | cut -c1-120)" >> "$O/probe.log"
  pkill -f "pilot.py.*--tag $T " 
done
sleep 2
echo "$(date -u '+%H:%M:%S') probes ended; pilots left: $(ps -axo command | grep -c '[p]ilot.py.*--tag probe')" >> "$O/probe.log"
