#!/bin/bash
# #1153 m384b: D 3.021 at M 384, race against dh170's call 1 (t5's order 2026-12-10). Build the start from the parabola through
# 3.022, 3.024, 3.026 (march_rn.py --build), then pilot.py to |F| < 1e-12 under the M 320 track's stop rules and --min_cut 10.
set -uo pipefail
L=$HOME/Source/choptuik-large-d-raw-i1153; F=$L/I1153-macm3/m384b; OUT=$F/D3.021race; P=$HOME/Source/choptuik-large-d-raw-push
Z1=$P/I1153-dh610/rn384/rn384_D3.0220_M384.npz; Z2=$L/I1153-macm3/rn/rn384_D3.0240_M384.npz; Z3=$P/I1153-dh610/rn384/rn384_D3.0260_M384.npz
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
date -u '+%Y-%m-%d %H:%M:%S UTC build start' >> $OUT/race.log
if [ ! -s $OUT/m3bs_D3.0210_M384.npz ]; then
  caffeinate -is nice -n 10 python i1153/march_rn.py --build $OUT $Z1 $Z2 $Z3 3.021 --tag m3b --threads 8 --refs $P >> $OUT/build.log 2>&1
  rc=$?; date -u "+%Y-%m-%d %H:%M:%S UTC build rc $rc" >> $OUT/race.log
  [ $rc = 0 ] || { echo "build rc $rc" > $OUT/race_stopped.txt; echo stop > $OUT/race.exit; exit 0; }
fi
date -u '+%Y-%m-%d %H:%M:%S UTC pilot start' >> $OUT/race.log
caffeinate -is nice -n 10 python i1153/pilot.py $OUT/m3bs_D3.0210_M384.npz $OUT --it_max 12 --tag m3b --threads 8 \
  --start_max 0.4 --min_cut 10 --gate_calls 3 --gate_F 1e-3 --tol 1e-12 >> $OUT/pilot.log 2>&1
rc=$?; date -u "+%Y-%m-%d %H:%M:%S UTC pilot rc $rc" >> $OUT/race.log
echo "rc $rc" > $OUT/race.exit
