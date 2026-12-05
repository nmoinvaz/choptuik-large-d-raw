#!/bin/bash
# usage: run_sing.sh TAG DATA ; runs from hp/ of the 1071 worktree, one command at a time at nice 10
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
N=$S/n1071/sing; PY=~/Source/venv-1169/bin/python
cd ~/Source/choptuik-1071n/hp
T=$1; D=$2; O=$N/out/$T; mkdir -p $O
t() { local n=$1; shift; local a=$(date +%s); nice -n 10 "$@" > $O/$n.log 2>&1; echo "$n rc=$? $(( $(date +%s)-a )) s" >> $O/times.txt; }
t noise_real   $PY sing_noise.py $D
t ratscan_D16x $PY sing_types.py ratscan $D --thin_dd=120 --Dmin=16 --drop_runs=up6 --Ms=2,3,4,5,6 --extra=1 --out=$O/ratscan_D16x.json
t reach_D36    $PY sing_types.py reach $D --thin_dd=120 --Dmin=36 --Ms=2,3,4,5,6 --extra=2 --out=$O/reach_D36.json
t taylor       $PY sing_types.py taylor $D --thin_dd=120 --Dmin=16 --drop_runs=up6 --K=14
