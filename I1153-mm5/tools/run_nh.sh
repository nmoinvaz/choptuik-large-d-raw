#!/bin/bash
# one pilot.py solve of a seed at M 384 on the half-node chart: run_nh.sh D THREADS ; 6 h cap, dh610's nh flags with tol 1e-28
D=$1; TH=$2; T=${D//./}
RAW=$HOME/Source/choptuik-large-d-raw/I1153-mm5; O=$RAW/out/D$D
mkdir -p $O; cd $HOME/Source/choptuik-i1231r5/hp/i1153 || exit 2
echo "$(date -u '+%F %T') UTC start D $D, main $(git -C ../.. rev-parse --short=9 HEAD), threads $TH, host $(hostname)" >> $O/run.log
timeout 21600 $HOME/Source/choptuik-i1231r5/.venv/bin/python -u pilot.py $RAW/states/seed_D${D}_M384.npz $O --replan --it_max 8 --tag nh$T \
  --threads $TH --start_max 0.4 --min_cut 0 --gate_calls 3 --gate_F 1e-3 --tol 1e-28 --floor_cut 10 --floor_dz 1e-12 >> $O/stdout.log 2>&1
echo "$(date -u '+%F %T') UTC end D $D, rc $?" >> $O/run.log
