#!/usr/bin/env bash
# #1153 step 3 on dh610, one step from the parabola through three converged states (t5, 5 Dec): waits for the file WAITRC (the
# rc of the solve that makes Z1; it must hold 0), then runs pilot.py at D with --prev Z2 --prev2 Z3, Delta0 from the M 512 series
# (series_at.py, which must pass its control), the 3-call/1e-3/2x gate, and --start_max and --tol as given (a step whose state only
# feeds the next predictor stops at --tol 1e-12; the last step of an M takes the default 1e-28). No replan.
# Run as: systemd-run --user --unit=i1153p5q-dDDDD-mM bash <this file> M WAITRC D START_MAX TOL Z1 Z2 Z3
set -u
M=$1; WAITRC=$2; D=$3; SMAX=$4; TOL=$5; Z1=$6; Z2=$7; Z3=$8
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
HP=$HOME/Source/choptuik-1153/hp
SERIES=$HOME/Source/choptuik-large-d-raw-push/I1067-dh610/series_D3.0475_M512_N12.npz
PRED=$HOME/Source/choptuik-large-d-raw-push/I1153-mac/p3/pilot_predictions.csv
PY=$HOME/Source/venv-1153/bin/python3
cd $RAW
stop() { echo "$1 ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p5q_stopped_M${M}_D$D.txt; exit 1; }
until [ -s $WAITRC ]; do sleep 20; done
[ "$(cat $WAITRC)" = 0 ] || stop "$WAITRC is not 0"
line=$($PY -I $HP/i1153/series_at.py $SERIES $PRED $D) || stop "series_at control failed at D $D"
D0=$(echo "$line" | awk '$1 == "D" {print $6}')
dn=$($PY -c "import sys; sys.path.insert(0, '$HP'); import lowD_dd; print(lowD_dd.dname($D))")
u=i1153p5q-d${D//./}-m$M
systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec=36000 bash -lc \
  "cd $HP && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $Z1 $RAW --D $D --Delta0 $D0 --prev $Z2 --prev2 $Z3 --it_max 12 --tag p5x --threads 10 --start_max $SMAX --tol $TOL --min_cut 2 --gate_calls 3 --gate_F 1e-3 > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
[ "$(cat $u.rc 2>/dev/null)" = 0 ] || stop "$u ended on '$(jq -r .reason p5x_D${dn}_M$M.json 2>/dev/null)'"
echo "D $D converged at M $M (tol $TOL)" > p5q_done_M${M}_D$D.txt
