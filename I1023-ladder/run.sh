#!/bin/bash
# run.sh PART: one process at a time, outputs in ~/sa1023; exit codes in logs/codes_PART.txt
part=$1; export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2
R=$HOME/raw1023; L="$HOME/venv/bin/python -u $HOME/w1023/solver/rt/rt_ladder.py"
mkdir -p ~/sa1023/{roots,dirs,logs}; cd ~/sa1023; c=logs/codes_$part.txt
go() { n=$1 cap=$2; shift 2; s=$(date +%s); timeout $cap nice -n 10 $L "$@" > logs/$n.log 2>&1; rc=$?; echo "$n rc $rc $(( $(date +%s) - s )) s, ended $(date -u +%H:%M:%S)" >> $c; return $rc; }
echo "start $(date -u '+%F %H:%M:%S') on $(uname -m)" > $c
case $part in
  121) go same 45m same $R/I1023-mac/grids/states/U0_101.npz &&
       go root_101x86 45m root $R/I1023-mac/grids/states/U0_101.npz --out roots/101x86.npz && go dirs_101x86 90m dirs roots/101x86.npz --out dirs/101x86 --rough 1 --smooth 1
       go root_121 45m root $R/I951-win/solves/k0c_D40_mutnorows_D40.0201_32x121.npz --out roots/121.npz && go dirs_121 90m dirs roots/121.npz --out dirs/121 --rough 8 --smooth 2
       go root_121b 45m root $R/I1023-mac/grids/states/U0_101.npz --N 121 --out roots/121b.npz ;;
  141) go root_141 45m root $R/I1023-mac/grids/states/U0_141.npz --out roots/141.npz && go dirs_141 90m dirs roots/141.npz --out dirs/141 --rough 8 --smooth 2 ;;
  161) go root_161 45m root $R/I1023-mac/grids/states/U0_141.npz --N 161 --out roots/161.npz && go dirs_161 90m dirs roots/161.npz --out dirs/161 --rough 12 --smooth 2 ;;
esac
echo "END $(date -u +%H:%M:%S)" >> $c
