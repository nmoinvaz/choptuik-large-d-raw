#!/bin/bash
# #1153 M 384 track on macm3: restart 3 (t5's nonfinite-start recovery for D 3.033, 2026-12-05 09:2x UTC): Z1 the replanned
# D 3.036 state (q384p), ladder 3.033 3.030, K3 6.87e5 from the last row of p5q_predictions.csv, --A_last 2.5e-3 kept.
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153
F=$RAW/I1153-macm3
OUT=$F/m384
S=$RAW/I1153-dh610/pilot
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3/hp
caffeinate -is nice -n 10 python3 i1153/chain_q.py $RAW I1153-macm3/m384 $OUT/q384p_D3.0360_M384.npz $OUT/q384_D3.0380_M384.npz \
  $S/replan_D3.0425_M384.npz 3.033 3.030 --threads 8 --k3 6.87e5 --A_last 2.5e-3 >> $F/chain_m384.log 2>&1
echo $? > $F/chain.exit
