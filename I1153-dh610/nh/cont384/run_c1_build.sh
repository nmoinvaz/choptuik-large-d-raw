#!/bin/bash
# #1153 cont384: build the start of D $1 (parabola through the nh states of 3.022, 3.024, 3.026 with k >= 60 of a_h and m_h held at Z1),
# no solve. Controls first (each must exit 1): sign and zero. The plain parabola (--hold_k 0) is built beside it. 6 threads.
# bash run_c1_build.sh 3.0195
set -u
D=$1
LIVE=$HOME/Source/choptuik-large-d-raw
O=$LIVE/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
T=6
Z1=${Z1:-$O/states/nh_D3.0220_M384.npz}; Z2=$O/states/nhs_D3.0240_M384.npz; Z3=$O/states/nhs_D3.0260_M384.npz
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }
for z in $Z1 $Z2 $Z3; do [ -e $z ] || { log "missing $z"; exit 3; }; done
mkdir -p $O/D$D
TAG=c$(echo $D | tr -d .)
for mu in sign zero; do
  [ -e $O/D$D/${TAG}_${mu}_build.out ] && continue
  nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag ${TAG}_$mu --threads $T --mutate $mu --delta0 quad \
    --hold_k 60 --refs $LIVE-push > $O/D$D/${TAG}_${mu}_build.out 2>&1
  rc=$?; log "D $D control $mu rc $rc (must be 1)"
  [ $rc = 1 ] || { log "control $mu did not fail: stop"; exit 5; }
done
[ -e $O/D$D/${TAG}p_build.out ] || nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag ${TAG}p --threads $T --delta0 quad \
  --hold_k 0 --refs $LIVE-push > $O/D$D/${TAG}p_build.out 2>&1
log "D $D plain control done"
nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag $TAG --threads $T --delta0 quad --hold_k 60 --refs $LIVE-push > $O/D$D/${TAG}_build.out 2>&1
rc=$?; log "D $D build rc $rc"
exit $rc
