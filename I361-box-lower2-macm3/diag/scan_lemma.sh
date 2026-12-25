#!/bin/bash
# scan_lemma.sh J RDISC...: Lemma 1 on the disc of the top half of [1/250, 41/10000], for a block J and disc radii
cd /Users/nathan/Source/out-361low2
J=$1; shift
for rd in "$@"; do
  log=logs/disc_J${J}_rd${rd/\//-}.log
  nice -n 10 /Users/nathan/Source/venv-360n/bin/python -u diag/disc_only.py interval 1 --cut=2 --J=$J --Jw=160 --L=151 --ratio=11/10 --rdisc=$rd --pd=11 --centre=$PWD/centre_r4.json.gz --out=$PWD/box_r5 > $log 2>&1
  echo "J $J rdisc $rd exit $? : $(grep -E 'disc:|does not' $log | tail -1 | cut -d' ' -f1-)"
done
