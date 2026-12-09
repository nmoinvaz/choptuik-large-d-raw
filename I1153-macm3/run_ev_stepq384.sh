#!/bin/bash
# #1153 D 3.020 at M 384: residual of each predictor's start (t5's order 2026-12-09 ~04:10 UTC). Waits for the M 384 jac_diag to end.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
R=$HOME/Source/choptuik-large-d-raw-push
O=$F/stepq384
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
while [ ! -f $F/m384diag_3020.exit ]; do sleep 30; done
Z1=$R/I1153-dh610/rn384/rn384_D3.0220_M384_fail.npz
Z2=$F/rn/rn384_D3.0240_M384.npz
Z3=$F/rn/rn384_D3.0280_M384.npz
D0=$(python3 -I i1153/series_at.py $R/I1067-dh610/series_D3.0475_M512_N12.npz $R/I1153-mac/p3/pilot_predictions.csv 3.020 | awk '/^D /{print $6}')
echo "$(date -u '+%H:%M:%S UTC') Delta0 $D0" >> $F/stepq384_ev.log
ev() { # tag, extra args
  nice -n 10 caffeinate -is python i1153/pilot.py $Z1 $O --D 3.020 --Delta0 $D0 "${@:2}" --it_max 0 --start_max 1e9 --tag $1 --threads 8 >> $F/stepq384_ev_pilot.log 2>&1
  echo "$(date -u '+%H:%M:%S UTC') $1 rc $?" >> $F/stepq384_ev.log
}
ev evA
ev evB --prev $Z2
ev evC --prev $Z2 --prev2 $Z3
Z4=$R/I1153-dh610/rn384/rn384_D3.0260_M384.npz
[ -f $Z4 ] || Z4=$R/I1153-dh610/rn384/rn384_D3.0260_M384_fail.npz
if [ "$(jq -r .converged $R/I1153-dh610/rn384/rn384_D3.0260_M384.json 2>/dev/null)" = "true" ]; then
  ev evD --prev $Z2 --prev2 $Z4
else
  echo "$(date -u '+%H:%M:%S UTC') evD skipped: dh610's 3.026 M 384 not converged in the checkout" >> $F/stepq384_ev.log
fi
echo done > $F/stepq384_ev.exit
