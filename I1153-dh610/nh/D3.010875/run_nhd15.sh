#!/bin/bash
# #1153 D 3.010875: the Jacobian's weakest singular directions at the converged 3.0110r and at the 3.010875 start (jac_diag.py, no Newton run).
# usage: systemd-run --user --unit=i1153nhd15a bash run_nhd15.sh 3110r ; ... --unit=i1153nhd15b bash run_nhd15.sh 310875s
set -u
R=$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh; O=$R/D3.010875/diag
PY=$HOME/Source/venv-1153/bin/python3
case $1 in
  3110r) S=$R/D3.0110/nh3110r_D3.0110_M320.npz ;;
  310875s) S=$R/D3.010875/nh310875s_D3.010875_M320.npz ;;
  *) exit 2 ;;
esac
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
nice -n 10 $PY -u i1153/jac_diag.py $S $O --tag nhd$1 --threads 10 > $O/nhd$1.out 2>&1
echo $? > $O/nhd$1.rc
