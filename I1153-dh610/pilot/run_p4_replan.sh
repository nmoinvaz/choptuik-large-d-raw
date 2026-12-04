#!/usr/bin/env bash
# #1153 step 2 on dh610: pilot.py --replan at the converged D 3.0425 states, checked by replan_check.py (bars written before
# the runs). Order: the control at M 320 (a coarse plan, --tol_step 1e-6, whose Delta must miss the bar), the replan at M 320,
# the replan at M 384. Each solve is its own systemd unit with a 10 h cap (36000 s; the control 1 h). The chain stops when the
# control does not miss the Delta bar (a crash of the check does not count as a miss) or a replan run does not converge or
# misses its bar. Run as: systemd-run --user --unit=i1153p4 bash run_p4_replan.sh
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
CHK="python3 -I $HOME/Source/choptuik-1153/hp/i1153/replan_check.py"
run() {  # unit, cap seconds, tag, M, extra pilot.py arguments
  local u=$1 cap=$2 tag=$3 M=$4; shift 4
  systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec="$cap" bash -lc \
    "cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $RAW/pilot_D3.0425_M$M.npz $RAW --replan --tag $tag --threads 10 $* > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
}
stop() { echo "$1 ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p4_replan_stopped.txt; exit 1; }
cd $RAW
run i1153p4-ctl-m320 3600 replan_ctl 320 --tol_step 1e-6
$CHK replan_ctl_D3.0425_M320.json pilot_D3.0425_M320.json > replan_check_control.log 2>&1; echo $? > replan_check_control.rc
[ "$(cat replan_check_control.rc)" = 1 ] && grep -q "FAIL  |Delta" replan_check_control.log || stop "the control passed the bar or its check failed to run: the bar cannot fail"
for M in 320 384; do
  run i1153p4-m$M 36000 replan $M
  [ "$(cat i1153p4-m$M.rc 2>/dev/null)" = 0 ] || stop "i1153p4-m$M did not converge"
  $CHK replan_D3.0425_M$M.json pilot_D3.0425_M$M.json > replan_check_M$M.log 2>&1; echo $? > replan_check_M$M.rc
  [ "$(cat replan_check_M$M.rc)" = 0 ] || stop "replan_check at M $M failed"
done
