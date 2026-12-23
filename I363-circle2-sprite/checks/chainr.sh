#!/bin/bash
# chainr.sh J SEED [seedray]: sector J run backwards from the last records of SEED's file; each run under 20 minutes, resumed up to 4 times
cd ~/w363g/solver/inner_stokes
D=~/raw363/I363-circle2-sprite/R12K16
J=$1; S=$2; SR=$3
for a in 1 2 3 4; do
  if [ ! -e $D/sector_R12_K16_$J.jsonl ]; then SEED="--seed=$D/sector_R12_K16_$S.jsonl"; [ -n "$SR" ] && SEED="$SEED --seedray"; else SEED=""; fi
  L=$D/sector_${J}_rev_$(date -u +%H%M%S).log
  nice -n 10 timeout 1150 $HOME/venv/bin/python -u complex_amp_sector.py go 12 16 $J $D/sector_R12_K16_$J.jsonl --tmax=1050 --rev --dx0=0.1 --dxmax=0.3 $SEED > $L 2>&1
  rc=$?; echo "sector $J (backwards) attempt $a rc $rc $(date -u +%H:%M)" >> $D/chain_status.log
  [ $rc = 0 ] && break
  grep -q "^STOP: no contour\|^STOP: the upper band" $L && break
done
