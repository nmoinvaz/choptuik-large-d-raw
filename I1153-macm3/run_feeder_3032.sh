#!/bin/bash
# #1153 M 384 on macm3, t5's hc 2026-12-05 14:4x UTC: D 3.032 as a feeder at A 2.5e-3 (chain_q's feeder flags, run directly:
# chain_q gives a feeder only A 1.45e-3), Z1 the 3.033 state replanned onto A 2.5e-3 (q384a), prev 3.036 (q384p), prev2 3.038.
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153
F=$RAW/I1153-macm3
OUT=$F/m384
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3/hp
caffeinate -is nice -n 10 python3 i1153/pilot.py $OUT/q384a_D3.0330_M384_fail.npz $OUT --D 3.032 --Delta0 2.332894624375 \
  --prev $OUT/q384p_D3.0360_M384.npz --prev2 $OUT/q384_D3.0380_M384.npz --it_max 12 --tag q384 --threads 8 --start_max 0.4 \
  --min_cut 2 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 --A 2.5e-3 >> $F/chain_m384.log 2>&1
echo $? > $F/feeder_3032.exit
