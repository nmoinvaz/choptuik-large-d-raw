#!/bin/bash
# the scale scan of every ray made or read here, with the centre's excess added; 3 at a time
source ~/out1081/scripts/env.sh
RAW=$HOME/choptuik-large-d-raw
X1=$(jsonkey $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc1/ray.json x)
X2=$(jsonkey $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc2/ray.json x)
S() { local n=$1; nice -n 10 $PY $OUT/scripts/scale_scan.py "$@" > $OUT/logs/scan2_$n.txt 2>&1; }
S fund_h1.1e-9 "$P3" 1.1e-9 $NEW/lemma6b1_runs_M3_cert &
S fund_h1e-9   "$P3" 1e-9   $OUT/runs/fund_h9 &
S fund_h1e-11  "$P3" 1e-11  $OUT/runs/fund_h11 &
wait
S fund_h1e-13  "$P3" 1e-13  $OUT/runs/fund_h13 &
S exc1_h1e-9   "$X1" 1e-9   $OUT/runs/exc1_h9 &
S exc2_h1e-9   "$X2" 1e-9   $OUT/runs/exc2_h9 &
wait
S exc1_h1e-11  "$X1" 1e-11  $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc1 &
S exc2_h1e-11  "$X2" 1e-11  $RAW/I1079-macm3/h2/lemma6b1_runs_M3_exc2 &
S exc1_h1e-13  "$X1" 1e-13  $OUT/runs/exc1_h13 &
wait
S exc2_h1e-13  "$X2" 1e-13  $OUT/runs/exc2_h13 &
S exc2_h1e-12  "$X2" 1e-12  $OUT/runs/exc2_h12 &
wait
