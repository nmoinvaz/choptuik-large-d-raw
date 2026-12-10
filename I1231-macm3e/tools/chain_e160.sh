#!/bin/bash
# chain_e160.sh LANE PRED THREADS "NAME STARTFILE" ... : M 160 f64 lifts of one lane (nodes 0.01..0.7,0.9, kc 80); a stopped point ends the lane
LANE=$1; PRED=$2; TH=$3; shift 3
cd $HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3e
for item in "$@"; do
  set -- $item
  bash tools/e_point.sh $1 160 $2 f64 0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.9 80 $PRED $TH
  rc=$(head -1 logs/$1.exit)
  if [ "$rc" != "rc 0" ]; then echo "lane $LANE: $1 ended with $rc, lane stopped" >> logs/points.exit; exit 1; fi
done
echo "lane $LANE done" >> logs/points.exit
