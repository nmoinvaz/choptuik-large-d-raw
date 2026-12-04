#!/bin/bash
# run_kf.sh TAG STATE KFREEZE [PLANT]: one full-mode polish of inputs/STATE at kfreeze KFREEZE; record rec_TAG.jsonl, polished state
# states_kf/TAG/. nice 10, two threads, one hour at most (the pilot's stop rule).
F=$HOME/Source/choptuik-large-d-raw/I1176-dh170
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
tag=$1; state=$2; kf=$3; plant=${4:-0}
cd $HOME/Source/choptuik-1176/hp || exit 1
date -u "+%Y-%m-%d %H:%M:%S start $tag"
nice -n 10 timeout 3600 $PY qd_window.py $F/rec_$tag.jsonl $F/inputs/$state --mode full --kfreeze $kf --plant $plant --threads 2 --states $F/states_kf/$tag
echo "exit $?"
date -u "+%Y-%m-%d %H:%M:%S end $tag"
