#!/bin/bash
# #1153 cont384, t5's predictor test: Delta0 from the series, then the cubic after node_half of 3.028; then the residual by block of each start. 6 threads.
set -u
LIVE=$HOME/Source/choptuik-large-d-raw
O=$LIVE/I1153-dh610/nh/cont384
PY=$HOME/Source/venv-1153/bin/python3
Z1=$O/states/nh_D3.0220_M384.npz; Z2=$O/states/nhs_D3.0240_M384.npz; Z3=$O/states/nhs_D3.0260_M384.npz; Z4=$O/states/nhs_D3.0280_M384.npz
cd $HOME/Source/choptuik-1153-nh/hp || exit 1
log() { echo "$(date -u '+%F %T') UTC $*" >> $O/run.out; }
while pgrep -f "run_c1_build.sh" >/dev/null; do sleep 10; done
while pgrep -f "node_half.py" >/dev/null; do sleep 10; done
[ -e $Z4 ] || { log "variants: missing $Z4"; exit 3; }
b() { # D tag extra args
  D=$1; tag=$2; shift 2
  [ -e $O/D$D/${tag}s_D${D}_M384.npz ] && return 0
  nice -n 10 $PY -u i1153/march_rn.py --build $O/D$D $Z1 $Z2 $Z3 $D --tag $tag --threads 6 --hold_k 60 --refs $LIVE-push "$@" > $O/D$D/${tag}_build.out 2>&1
  log "variants: D $D $tag rc $?"
}
for D in 3.0195 3.0207; do b $D c${D//./}sr --delta0 series; done
for mu in sign zero; do
  nice -n 10 $PY -u i1153/march_rn.py --build $O/D3.0195 $Z1 $Z2 $Z3 3.0195 --tag cz4_$mu --threads 6 --hold_k 60 --refs $LIVE-push --z4 $Z4 --delta0 series --mutate $mu > $O/D3.0195/cz4_${mu}_build.out 2>&1
  rc=$?; log "variants: z4 control $mu rc $rc (must be 1)"; [ $rc = 1 ] || exit 5
done
for D in 3.0195 3.0207; do b $D c${D//./}cs --z4 $Z4 --delta0 series; b $D c${D//./}cq --z4 $Z4 --delta0 quad; done
for D in 3.0195 3.0207; do
  t=c${D//./}
  files=""; for v in s sr cs cq; do f=$O/D$D/${t}${v}_D${D}_M384.npz; [ -e $f ] && files="$files $f"; done
  nice -n 10 $PY -u $O/blockF.py $files --threads 6 --out $O/D$D/blockF_$D.md > $O/logs/blockF_$D.out 2>&1
  log "variants: blockF $D rc $?"
done
log "variants done"
