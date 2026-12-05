#!/bin/bash
# first-step previews (lam 1 only) of the two variant plants, before their polishes (PLAN4.md addendum)
F=$HOME/Source/choptuik-large-d-raw/I1192-dh170
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
cd $HOME/Source/choptuik-1192/hp || exit 1
for S in 1e-17 5e-15; do
  date -u "+%Y-%m-%d %H:%M:%S start preview $S"
  nice -n 10 $PY $F/b3_diag.py $F/diag_pl13_${S}_D40.json $F/states_kf/k13_D40/up7_D40.0201_full.npz 13 $S 1
  echo "exit $?"
  date -u "+%Y-%m-%d %H:%M:%S end preview $S"
done
