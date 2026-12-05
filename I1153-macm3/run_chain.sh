#!/bin/bash
# #1153 M 384 track on macm3: t5's chain_q.py command (hc 2026-12-05), detached. Rerunning resumes.
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153
F=$RAW/I1153-macm3
S=$RAW/I1153-dh610/pilot
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3/hp
caffeinate -is nice -n 10 python3 i1153/chain_q.py $RAW I1153-macm3/m384 $S/replan_D3.0425_M384.npz $S/pilot_D3.0430_M384.npz \
  $S/pilot_D3.043150_M384.npz 3.038 3.036 3.033 3.030 --threads 8 --k3 5.9e5 >> $F/chain_m384.log 2>&1
echo $? > $F/chain.exit
