#!/bin/bash
# One arm of #360's order test: the M = 7 main box for 400 steps at Taylor orders NT/NJ (args 1, 2).
NT="$1"; NJ="$2"
OUT=/home/nathan/Source/raw-i360k/I360-dh610/order_pilot
cd /home/nathan/Source/t5-i360p/solver/proof || exit 2
echo "# order_pilot NTAY $NT NJAC $NJ start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, commit $(git rev-parse --short=8 HEAD)" > "$OUT/ord$NT.log"
CERTIFY_M_NTAY=$NT CERTIFY_M_NJAC=$NJ nice -n 10 /home/nathan/Source/venv-1274/bin/python certify_M2.py box 7 \
  --chart=data/A_M2_chart_M7.json --h=1e-14 --w=1e-29,1e-31,1e-32 --pilot=400 \
  --out="$OUT/ord$NT.json" --log="$OUT/ord$NT.steps.log" >> "$OUT/ord$NT.log" 2>&1
rc=$?
echo "# end $(date -u '+%Y-%m-%d %H:%M:%S') UTC, exit $rc" >> "$OUT/ord$NT.log"
exit $rc
