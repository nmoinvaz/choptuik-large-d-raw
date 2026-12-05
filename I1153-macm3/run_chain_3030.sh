#!/bin/bash
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153; F=$RAW/I1153-macm3; OUT=$F/m384
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3/hp
caffeinate -is nice -n 10 python3 i1153/chain_q.py $RAW I1153-macm3/m384 $OUT/q384_D3.0320_M384.npz $OUT/q384_D3.0330_M384.npz $OUT/q384p_D3.0360_M384.npz 3.030 --threads 8 --k3 1.244e6 --A_last 2.5e-3 >> $F/chain_m384.log 2>&1
echo $? > $F/chain3030.exit
