#!/bin/bash
# #1153: four start builds at D 3.015 and 3.0155 from the 3.016, 3.017, 3.018 states, no Newton calls (t5's order, 2026-12-10).
#   systemd-run --user --unit=i1153m315t bash run_m315t.sh
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
R=$LIVE/I1153-dh610
O=$R/m315t
PY=$HOME/Source/venv-1153/bin/python3
Z="$R/m317/D3.016/m317r_D3.0160_M320.npz $R/m317/D3.017/m317r_D3.0170_M320.npz $R/m318b/m318br_D3.0180_M320.npz"
cd $HOME/Source/choptuik-1153-renode/hp || exit 1
echo "$(date -u '+%H:%M:%S') UTC m315t start, rev $(git rev-parse --short=8 HEAD)" >> $O/run.out
for job in "3.015 quad q15" "3.0155 series s155" "3.0155 quad q155" "3.015 series s15"; do
  set -- $job
  nice -n 10 $PY -I -u i1153/march_rn.py --build $O $Z $1 --delta0 $2 --tag $3 --threads 10 --eps0 5e-4 --kmax 80 --refs $LIVE-push > $O/$3.out 2>&1
  c=$?
  echo "$(date -u '+%H:%M:%S') UTC $3 (D $1, delta0 $2) rc $c" >> $O/run.out
done
