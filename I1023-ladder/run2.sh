#!/bin/bash
# run2.sh PART: the parts asked for at 03:35 UTC; same code and folders as run.sh
part=$1; export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2
R=$HOME/raw1023; L="$HOME/venv/bin/python -u $HOME/w1023/solver/rt/rt_ladder.py"
mkdir -p ~/sa1023/{roots,dirs,logs}; cd ~/sa1023; c=logs/codes_$part.txt
go() { n=$1 cap=$2; shift 2; s=$(date +%s); timeout $cap nice -n 10 $L "$@" >> logs/$n.log 2>&1; rc=$?; echo "$n rc $rc $(( $(date +%s) - s )) s, ended $(date -u +%H:%M:%S)" >> $c; return $rc; }
echo "start $(date -u '+%F %H:%M:%S') on $(uname -m)" > $c
case $part in
  101more) go dirs_101x86 120m dirs roots/101x86.npz --out dirs/101x86 --rough 8 --smooth 2 ;;
  101k7) go root_101k7 60m root $R/I1023-mac/grids/states/U0_101.npz --horizon 7 --out roots/101k7.npz && go dirs_101k7 180m dirs roots/101k7.npz --out dirs/101k7 --rough 6 --smooth 0 ;;
esac
echo "END $(date -u +%H:%M:%S)" >> $c
