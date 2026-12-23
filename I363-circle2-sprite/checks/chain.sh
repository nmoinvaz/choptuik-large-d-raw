#!/bin/bash
# chain.sh J SEEDJ [WAITPID]: sector J of K = 16 from the arc end of SEEDJ's file; each run under 20 minutes, resumed up to 4 times
cd ~/w363g/solver/inner_stokes
D=~/raw363/I363-circle2-sprite/R12K16
J=$1; S=$2; W=$3
if [ -n "$W" ]; then while kill -0 $W 2>/dev/null; do sleep 10; done; fi
for a in 1 2 3 4; do
  if [ "$a" = 1 ] && [ ! -e $D/sector_R12_K16_$J.jsonl ]; then SEED="--seed=$D/sector_R12_K16_$S.jsonl"; else SEED=""; fi
  nice -n 10 timeout 1150 $HOME/venv/bin/python -u complex_amp_sector.py go 12 16 $J $D/sector_R12_K16_$J.jsonl --tmax=1050 $SEED > $D/sector_${J}_chain$a.log 2>&1
  rc=$?; echo "sector $J attempt $a rc $rc $(date -u +%H:%M)" >> $D/chain_status.log
  [ $rc = 0 ] && break
  # a stop that no resume can change
  grep -q "^STOP: no contour\|^STOP: the upper band" $D/sector_${J}_chain$a.log && break
done
