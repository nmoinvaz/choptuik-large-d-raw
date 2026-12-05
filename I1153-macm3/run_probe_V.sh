#!/bin/bash
# Between calls 2 and 3 of D 3.030: pause the chain's pilot at the start of call 3, probe the M 384 seed resampled from
# dh610's M 320 D 3.030 state (--it_max 0, no Newton call), then continue the pilot. Status lines go to probeV.status.
set -uo pipefail
RAW=$HOME/Source/choptuik-large-d-raw-i1153; F=$RAW/I1153-macm3; OUT=$F/m384
LOG=$OUT/q384_D3.0300_M384.log; ST=$F/probeV.status; PGID=88127
source $HOME/Source/venv-macm3-i1153/bin/activate
until grep -q "Newton call 3 of at most" "$LOG" || [ -e "$F/chain3030.exit" ]; do sleep 1; done
if [ -e "$F/chain3030.exit" ]; then echo "$(date -u '+%H:%M:%S') chain ended before call 3: no probe" >> $ST; exit 0; fi
PID=$(ps -axo pid=,pgid=,command= | awk -v g=$PGID '$2==g && /i1153\/pilot\.py/ && !/chain_q/ {print $1}' | head -1)
[ -n "$PID" ] || { echo "$(date -u '+%H:%M:%S') no pilot pid: no probe" >> $ST; exit 1; }
cleanup() { kill -CONT $PID 2>/dev/null; echo "$(date -u '+%H:%M:%S') pilot $PID continued (state $(ps -o stat= -p $PID))" >> $ST; }
trap cleanup EXIT
kill -STOP $PID; sleep 1
echo "$(date -u '+%H:%M:%S') pilot $PID stopped (state $(ps -o stat= -p $PID)); probe starts" >> $ST
cd $HOME/Source/choptuik-i1153m3/hp
caffeinate -is python3 i1153/pilot.py $OUT/seed384_from320_D3.0300.npz $OUT --D 3.030 --it_max 0 --A 2.5e-3 --tag probeq384V \
    --threads 8 > $OUT/probeq384V.out 2>&1 &
PP=$!
for i in $(seq 1 600); do kill -0 $PP 2>/dev/null || break; sleep 1; done
if kill -0 $PP 2>/dev/null; then kill -TERM $PP; echo "$(date -u '+%H:%M:%S') probe killed at the 600 s cap" >> $ST; fi
wait $PP 2>/dev/null; echo "$(date -u '+%H:%M:%S') probe rc $?" >> $ST
