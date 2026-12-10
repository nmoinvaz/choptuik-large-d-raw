#!/bin/bash
# chain_node9.sh LANE PRED THREADS D1 D2 ... : the node-0.9 lifts of one lane in turn; a stopped point ends the lane
LANE=$1; PRED=$2; TH=$3; shift 3
cd $HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3d
for D in "$@"; do
  bash tools/m192_node.sh $D 600 $PRED $TH
  rc=$(cat logs/D${D}_n9_ks600.exit | head -1)
  if [ "$rc" != "rc 0" ]; then
    echo "lane $LANE: D $D ended with $rc, lane stopped" >> logs/points.exit
    exit 1
  fi
done
echo "lane $LANE done" >> logs/points.exit
