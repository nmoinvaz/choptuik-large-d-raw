#!/bin/zsh
# usage: stage.sh scan|refine|res NAME args...   (4 parts in parallel under nice; waits)
source ~/venv/bin/activate
cd ~/wac30/solver/harmony/larson_penston
kind=$1; name=$2; shift 2
d=~/outac30/raw/$name
mkdir -p $d
case $kind in
  scan)
    for i in 0 1 2 3; do nice -n 10 python3 sonic_scan.py scan --part $i/4 --out $d/pts_$i.jsonl "$@" > $d/scan_$i.log 2>&1 & done; wait
    cat $d/pts_0.jsonl $d/pts_1.jsonl $d/pts_2.jsonl $d/pts_3.jsonl > $d/points_all.jsonl ;;
  refine)
    for i in 0 1 2 3; do nice -n 10 python3 sonic_scan.py refine --points $d/points_all.jsonl --part $i/4 --out $d/roots_$i.jsonl "$@" > $d/refine_$i.log 2>&1 & done; wait
    cat $d/roots_*.jsonl > $d/roots_all.jsonl 2>/dev/null ;;
esac
echo done $kind $name $(date -u +%H:%M)
