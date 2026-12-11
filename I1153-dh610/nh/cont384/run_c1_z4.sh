#!/bin/bash
# #1153 cont384: cubic start (z4) with the parabola's Delta0 and hold k 60 for one D, THREADS (default 4); then the residual by block.
set -u
D=$1; TH=${2:-4}
LIVE=$HOME/Source/choptuik-large-d-raw
O=$LIVE/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
Z1=$O/states/nh_D3.0220_M384.npz; Z2=$O/states/nhs_D3.0240_M384.npz; Z3=$O/states/nhs_D3.0260_M384.npz; Z4=$O/states/nhs_D3.0280_M384.npz
t=c${D//./}
mkdir -p $O/D$D
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag ${t}cq --threads $TH --hold_k 60 --refs $LIVE-push --z4 $Z4 --delta0 quad > $O/D$D/${t}cq_build.out 2>&1
rc=$?
echo "$(date -u '+%F %T') UTC D $D cubic build rc $rc" >> $O/run.out
[ $rc = 0 ] || exit $rc
nice -n 10 $PY -u $O/blockF.py $O/D$D/${t}cqs_D${D}_M384.npz --threads $TH --out $O/D$D/blockF_$D.md > $O/logs/blockF_$D.out 2>&1
echo "$(date -u '+%F %T') UTC D $D blockF rc $?" >> $O/run.out
