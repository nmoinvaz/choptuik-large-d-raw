#!/usr/bin/env bash
# #1153 step 3 on dh610, stepped: D 3.040, 3.035, 3.030 at one M, each from the converged state above it (the start state is
# the converged D 3.0425 state replanned at M, 841 tilted steps at M 320), Delta0 from the M 512 series (series_at.py). After a
# solve whose own plan is longer than the plan it used (plan closure, p5_check.py bar 5) the converged state is replanned and
# re-converged (pilot.py --replan) before the next D. With a third argument, waits for that unit (the jump solve at D 3.03 under
# pilot.py's stop rule) and goes on only when it ended on reason cut or gate. Each solve is its own systemd unit with a 10 h cap.
# Run as: systemd-run --user --unit=i1153p5s-mM bash <this file> M START.npz [WAITUNIT]
set -u
M=$1; STATE=$2; WAIT=${3:-}
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
run() {  # unit, cap seconds, pilot.py arguments
  local u=$1 cap=$2; shift 2
  systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec="$cap" bash -lc \
    "cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $* > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
}
stop() { echo "$1 ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p5s_stopped_M$M.txt; exit 1; }
cd $RAW
if [ -n "$WAIT" ]; then
  while systemctl --user is-active --quiet $WAIT.service; do sleep 20; done
  why=$(jq -r .reason p5r_D3.0300_M$M.json 2>/dev/null)
  case "$why" in
    cut|gate) ;;
    tol|floor) echo "the jump to D 3.03 converged" > p5s_done_M$M.txt; exit 0 ;;
    *) stop "the jump solve ended on '$why', not on the stop rule" ;;
  esac
fi
for pair in "3.0400 2.405351653076" "3.0350 2.361133864600" "3.0300 2.313268307356"; do
  set -- $pair; D=$1; D0=$2
  u=i1153p5s-d${D//./}-m$M
  run $u 36000 $STATE $RAW --D $D --Delta0 $D0 --it_max 12 --tag p5s --threads 10
  [ "$(cat $u.rc 2>/dev/null)" = 0 ] || stop "$u did not converge"
  STATE=$RAW/p5s_D${D}_M$M.npz
  if ! jq -e '.own_plan_steps <= .steps_tilted' p5s_D${D}_M$M.json > /dev/null; then
    run $u-replan 36000 $STATE $RAW --replan --tag p5sr --threads 10
    [ "$(cat $u-replan.rc 2>/dev/null)" = 0 ] || stop "$u-replan did not converge"
    STATE=$RAW/p5sr_D${D}_M$M.npz
  fi
done
echo "D 3.040, 3.035 and 3.030 converged at M $M" > p5s_done_M$M.txt
