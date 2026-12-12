#!/bin/bash
# #1153 cont384: build the start of D $1 (cubic through the nh states of 3.0211, 3.0220 and the node states of 3.024, 3.026, with k >= 60 of
# a_h and m_h held at Z1), no solve. Controls first (each must exit 1): sign and zero. 10 threads.
# systemd-run --user --unit=i1153c2b bash run_c2_build.sh 3.0202
set -u
D=$1
LIVE=$HOME/Source/choptuik-large-d-raw
O=$LIVE/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
T=10
Z1=$O/states/nh_D3.0211_M384.npz; Z2=$O/states/nh_D3.0220_M384.npz; Z3=$O/states/nhs_D3.0240_M384.npz; Z4=$O/states/nhs_D3.0260_M384.npz
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }
for z in $Z1 $Z2 $Z3 $Z4; do [ -e $z ] || { log "missing $z"; exit 3; }; done
mkdir -p $O/D$D
t=c${D//./}
for mu in sign zero; do
  nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag ${t}_$mu --threads $T --mutate $mu --delta0 quad \
    --hold_k 60 --z4 $Z4 --refs $LIVE-push > $O/D$D/${t}_${mu}_build.out 2>&1
  rc=$?; log "D $D control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag ${t}q --threads $T --delta0 quad --hold_k 60 --z4 $Z4 --refs $LIVE-push > $O/D$D/${t}q_build.out 2>&1
rc=$?; log "D $D build rc $rc"
[ $rc = 0 ] || exit $rc
nice -n 10 $PY -u $O/blockF.py $O/D$D/${t}qs_D${D}_M384.npz --threads $T --out $O/D$D/blockF_$D.md > $O/logs/blockF_$D.out 2>&1
log "D $D blockF rc $?"
