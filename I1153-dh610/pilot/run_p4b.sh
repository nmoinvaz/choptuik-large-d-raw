#!/usr/bin/env bash
# #1153 steps 2 and 3 on dh610: replaces run_p4_replan.sh after its first unit (i1153p4-ctl-m320, the coarse-plan control) was already
# running under it. Waits for that unit, then: the control's check (replan_check.py must exit 1 on the Delta bar), the replan
# at M 320 and its check, then D 3.03 at M 320 from the stored converged D 3.0425 state (the stored plan, Delta0 the series' M512
# value). The replan at M 384 and D 3.03 at M 384 are started by hand after these results. Each solve is its own systemd unit with a
# 10 h cap (36000 s). The chain stops when the control does not miss the Delta bar (a crash of the check does not count as a
# miss), or a replan run does not converge or misses its bar, or the D 3.03 solve does not converge.
# Run as: systemd-run --user --unit=i1153p4b bash <this file>
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
CHK="python3 -I $HOME/Source/choptuik-1153/hp/i1153/replan_check.py"
run() {  # unit, cap seconds, pilot.py arguments
  local u=$1 cap=$2; shift 2
  systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec="$cap" bash -lc \
    "cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $* > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
}
stop() { echo "$1 ($(date -u '+%Y-%m-%d %H:%M') UTC)" > $RAW/p4_stopped.txt; exit 1; }
cd $RAW
while systemctl --user is-active --quiet i1153p4-ctl-m320.service; do sleep 20; done
[ "$(cat i1153p4-ctl-m320.rc 2>/dev/null)" = 0 ] || stop "i1153p4-ctl-m320 did not converge"
$CHK replan_ctl_D3.0425_M320.json pilot_D3.0425_M320.json > replan_check_control.log 2>&1; echo $? > replan_check_control.rc
[ "$(cat replan_check_control.rc)" = 1 ] && grep -q "FAIL  |Delta" replan_check_control.log || stop "the control passed the bar or its check failed to run: the bar cannot fail"
run i1153p4-m320 36000 $RAW/pilot_D3.0425_M320.npz $RAW --replan --tag replan --threads 10
[ "$(cat i1153p4-m320.rc 2>/dev/null)" = 0 ] || stop "i1153p4-m320 did not converge"
$CHK replan_D3.0425_M320.json pilot_D3.0425_M320.json > replan_check_M320.log 2>&1; echo $? > replan_check_M320.rc
[ "$(cat replan_check_M320.rc)" = 0 ] || stop "replan_check at M 320 failed"
run i1153p5-d3030-m320 36000 $RAW/pilot_D3.0425_M320.npz $RAW --D 3.03 --Delta0 2.313268307356 --it_max 12 --threads 10
[ "$(cat i1153p5-d3030-m320.rc 2>/dev/null)" = 0 ] || stop "i1153p5-d3030-m320 did not converge"
