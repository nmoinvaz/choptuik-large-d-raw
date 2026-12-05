#!/usr/bin/env bash
# #1153 step 3 on dh610, stepped from the secant predictor (t5, 4 Dec): each target D starts at
# z(D) = z1 + r (z1 - z2), r = (D - D1)/(D1 - D2), from the last two converged states (pilot.py --prev), Delta0 from the M 512
# series (series_at.py, which must pass its own control). A start with |F| >= 0.1 ends before any Newton call (reason start), and
# a solve ends on the stop rule of the jump (3 calls to |F| < 1e-3, every call cutting |F| by 2x); the chain then stops and is
# restarted by hand with a smaller step. After a solve whose own plan is longer than the plan it used (plan closure,
# p5_check.py bar 5) the converged state is replanned and re-converged (pilot.py --replan) before the next D. Each solve is its
# own systemd unit with a 10 h cap.
# Run as: systemd-run --user --unit=i1153p5x-mM bash <this file> M Z1.npz Z2.npz TARGET_D...
set -u
M=$1; Z1=$2; Z2=$3; shift 3
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
HP=$HOME/Source/choptuik-1153/hp
SERIES=$HOME/Source/choptuik-large-d-raw-push/I1067-dh610/series_D3.0475_M512_N12.npz
PRED=$HOME/Source/choptuik-large-d-raw-push/I1153-mac/p3/pilot_predictions.csv
PY=$HOME/Source/venv-1153/bin/python3
run() {  # unit, cap seconds, pilot.py arguments
  local u=$1 cap=$2; shift 2
  systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec="$cap" bash -lc \
    "cd $HP && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $* > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
}
stop() { echo "$1 ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p5x_stopped_M$M.txt; exit 1; }
cd $RAW
for D in "$@"; do
  # series_at prints "D <D> h <h> Delta <12 digits> tail_est <e>" and exits 1 when its control fails
  line=$($PY -I $HP/i1153/series_at.py $SERIES $PRED $D) || stop "series_at control failed at D $D"
  D0=$(echo "$line" | awk '$1 == "D" {print $6}')
  dn=$($PY -c "import sys; sys.path.insert(0, '$HP'); import lowD_dd; print(lowD_dd.dname($D))")
  u=i1153p5x-d${D//./}-m$M
  run $u 36000 $Z1 $RAW --D $D --Delta0 $D0 --prev $Z2 --it_max 12 --tag p5x --threads 10 \
      --start_max 0.1 --min_cut 2 --gate_calls 3 --gate_F 1e-3
  [ "$(cat $u.rc 2>/dev/null)" = 0 ] || stop "$u ended on '$(jq -r .reason p5x_D${dn}_M$M.json 2>/dev/null)'"
  S=$RAW/p5x_D${dn}_M$M.npz
  if ! jq -e '.own_plan_steps <= .steps_tilted' p5x_D${dn}_M$M.json > /dev/null; then
    run $u-replan 36000 $S $RAW --replan --tag p5xr --threads 10
    [ "$(cat $u-replan.rc 2>/dev/null)" = 0 ] || stop "$u-replan did not converge"
    S=$RAW/p5xr_D${dn}_M$M.npz
  fi
  Z2=$Z1; Z1=$S
done
echo "targets $* converged at M $M" > p5x_done_M$M.txt
