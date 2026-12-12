#!/bin/bash
# Hopf points of the kappa-model past D 6: the kappa = 0 mode continued in D, then kappa_c at chosen D
S=<scratch>
C=<repo>/solver/harmony/dss_explosions
PY=python3
cd $S
timeout 2400 nice -n 10 $PY $C/hopf_D.py 0.0 10.0 2.5933485008959507 0.8016327440549735 0.425146546474278 4.9993451025621 40 0.5 > k0_D10_40.jsonl 2> k0_D10_40.err
echo "k0 done rc $? $(date -u +%H:%M)" >> progress.txt
for D in 8 12 15 20 30 40; do
  line=$(grep "\"D\": $D.0," k0_D10_40.jsonl k0_D8.jsonl 2>/dev/null | head -1 | cut -d: -f2-)
  [ -z "$line" ] && { echo "D $D: no kappa=0 state" >> progress.txt; continue; }
  args=$(echo "$line" | $PY -c 'import json,sys; r=json.loads(sys.stdin.read()); print(r["omega"], r["f0"], r["lam85"][0], r["lam85"][1])')
  timeout 1800 nice -n 10 $PY $C/hopf_kappa.py $D $args 0.005 0.25 > hopf_k_D$D.jsonl 2> hopf_k_D$D.err
  echo "D $D rc $? $(date -u +%H:%M): $(tail -1 hopf_k_D$D.jsonl | cut -c1-200)" >> progress.txt
done
echo "done $(date -u +%H:%M)" >> progress.txt
