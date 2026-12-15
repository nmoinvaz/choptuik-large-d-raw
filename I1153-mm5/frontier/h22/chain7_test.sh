#!/bin/bash
# chain7_test.sh : dry tests of chain7.sh with stub build, pilot and lane scripts in fresh mktemp directories (no rm anywhere).
# Cases: (1) normal run inside the band (W19_newchart minus W19 = 4.40e-9), with KEEP exported to prove the build does not see it; (2) W21's walk check is no; (3) lane B stopped for another reason;
# (4) the build gate fails (pilot skipped, lane B still restarted); (5) control: a copy of chain7.sh without "env -u KEEP" must make case 1's assertion fail.
REAL=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python
fails=0
mk() {  # mk DIR CHECK PROBE_LINE : a test h22 directory
  local d=$1
  mkdir -p $d/W21 $d/W19 $d/trash
  echo "$2" > $d/W21/check.txt
  echo "lane B4 rc 0 00:00:00" > $d/lane_B4.out
  echo "00:00:00 $3" > $d/probe.txt
  echo "stop" > $d/lane_stop_B.txt
  echo '{"Delta_str": "2.0695591669125450"}' > $d/W19/nh3103125h22w_D3.010312_M320.json
  cat > $d/build_stub.sh <<'EOF'
#!/bin/bash
echo "build_stub args: $*" >> "$(dirname "$0")/calls.txt"
echo "KEEP=${KEEP-unset}" >> "$(dirname "$0")/calls.txt"
[ -n "$BUILD_FAIL" ] && { echo "BUILD no stub gate failed"; exit 1; }
echo "BUILD yes /nonexistent/start.npz F=1e-4"
EOF
  cat > $d/pjo_stub.sh <<'EOF'
#!/bin/bash
echo "pjo_stub args: $*" >> "$(dirname "$0")/calls.txt"
LOG=$1; shift; OUT=$2
echo "{\"Delta_str\": \"${NEWDELTA:-2.0695591713125450}\"}" > $OUT/nh3103125h22w_D3.010312_M320.json
EOF
  cat > $d/lane_stub.sh <<'EOF'
#!/bin/bash
echo "lane_stub args: $*" >> "$(dirname "$0")/calls.txt"
EOF
}
run() {  # run DIR SCRIPT
  local d=$1 s=$2
  H=$d S=$d T="$PY -I $REAL/lane_tools.py" BSH=$d/build_stub.sh PJO=$d/pjo_stub.sh LANEB=$d/lane_stub.sh PROBE=$d/probe.txt BOUT=$d/lane_B4.out \
    HPQ=$d TRASH=$d/trash bash $s > $d/chain.out 2>&1
  echo $?
}
ck() { if eval "$2"; then echo "  ok   $1"; else echo "  FAIL $1"; fails=$((fails+1)); fi; }

echo "case 1: normal run (KEEP=1 exported)"
d=$(mktemp -d); mk $d "yes True tol F 1e-27" "lane B: STOP file present, W23 not started"
export KEEP=1; rc=$(run $d $REAL/chain7.sh); unset KEEP
ck "rc 0" "[ $rc -eq 0 ]"
ck "build saw KEEP unset" "grep -q '^KEEP=unset' $d/calls.txt"
ck "build got D 3.0103125 and the four states W17 W16 W15 W14" "grep 'build_stub args' $d/calls.txt | grep -q 'W17.*W16.*W15.*W14'"
ck "pilot got --tol 1e-26 and --threads 10 and --chord_max 30" "grep 'pjo_stub' $d/calls.txt | grep -q -e '--tol 1e-26' && grep 'pjo_stub' $d/calls.txt | grep -q -e '--threads 10' && grep 'pjo_stub' $d/calls.txt | grep -q -e '--chord_max 30'"
ck "difference written, 4.4e-9" "grep -q 'W19_newchart minus W19 4.4000' $d/W19_newchart/diff_to_W19.txt"
ck "stop file renamed" "[ ! -f $d/lane_stop_B.txt ] && [ -f $d/lane_stop_B_W19_newchart.txt ]"
ck "lane B restarted with B 10 24" "grep -q 'lane_stub args: B 10 24' $d/calls.txt"
echo "case 2: W21 walk check no"
d=$(mktemp -d); mk $d "no (failed)" "lane B: STOP file present, W23 not started"
rc=$(run $d $REAL/chain7.sh)
ck "rc 1" "[ $rc -eq 1 ]"
ck "nothing called" "[ ! -f $d/calls.txt ]"
ck "stop file kept and note written" "[ -f $d/lane_stop_B.txt ] && [ -f $d/W19_newchart_not_run.txt ]"
echo "case 3: lane B stopped for another reason"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP, W22 failed its gate or walk check; lane stop for B only, lane A goes on"
rc=$(run $d $REAL/chain7.sh)
ck "rc 1 and nothing called" "[ $rc -eq 1 ] && [ ! -f $d/calls.txt ]"
echo "case 4: build gate fails"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export BUILD_FAIL=1; rc=$(run $d $REAL/chain7.sh); unset BUILD_FAIL
ck "rc 0, no pilot, lane B restarted" "[ $rc -eq 0 ] && ! grep -q pjo_stub $d/calls.txt && grep -q 'lane_stub args: B 10 24' $d/calls.txt"
ck "note written" "[ -f $d/W19_newchart_not_run.txt ]"
echo "case 5: control, chain7 without env -u KEEP must trip case 1's KEEP assertion"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
cp $REAL/chain7.sh $d/chain7_mut.sh
$PY -I - $d/chain7_mut.sh <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
assert s.count('env -u KEEP ') == 1
open(p, 'w').write(s.replace('env -u KEEP ', ''))
EOF
export KEEP=1; rc=$(run $d $d/chain7_mut.sh); unset KEEP
ck "mutant leaks KEEP to the build (so the case 1 assertion can fail)" "grep -q '^KEEP=1' $d/calls.txt"
echo "case 6: outside the band, high (4.60e-9)"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export NEWDELTA=2.0695591715125450; rc=$(run $d $REAL/chain7.sh); unset NEWDELTA
ck "rc 2" "[ $rc -eq 2 ]"
ck "pilot ran, lane B not restarted, stop file kept, note written" "grep -q pjo_stub $d/calls.txt && ! grep -q lane_stub $d/calls.txt && [ -f $d/lane_stop_B.txt ] && [ -f $d/W19_newchart_outside_band.txt ]"
echo "case 7: outside the band, low (4.20e-9)"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export NEWDELTA=2.0695591711125450; rc=$(run $d $REAL/chain7.sh); unset NEWDELTA
ck "rc 2 and lane B not restarted" "[ $rc -eq 2 ] && ! grep -q lane_stub $d/calls.txt"
echo "case 8: band edges (4.30e-9 and 4.45e-9 are inside)"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export NEWDELTA=2.0695591712125450; rc=$(run $d $REAL/chain7.sh); unset NEWDELTA
ck "4.30e-9 is inside: rc 0 and lane B restarted" "[ $rc -eq 0 ] && grep -q 'lane_stub args: B 10 24' $d/calls.txt"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export NEWDELTA=2.0695591713625450; rc=$(run $d $REAL/chain7.sh); unset NEWDELTA
ck "4.45e-9 is inside: rc 0 and lane B restarted" "[ $rc -eq 0 ] && grep -q 'lane_stub args: B 10 24' $d/calls.txt"
echo "case 9: control, a band widened to [0, 1] must restart lane B on 4.60e-9 (so case 6 can fail)"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export NEWDELTA=2.0695591715125450 BAND_LO=0 BAND_HI=1; rc=$(run $d $REAL/chain7.sh); unset NEWDELTA BAND_LO BAND_HI
ck "wide band restarts lane B" "[ $rc -eq 0 ] && grep -q lane_stub $d/calls.txt"
echo "case 10: unreadable difference"
d=$(mktemp -d); mk $d "yes True" "lane B: STOP file present, W23 not started"
export NEWDELTA=notanumber; rc=$(run $d $REAL/chain7.sh); unset NEWDELTA
ck "rc 3, lane B not restarted, note written" "[ $rc -eq 3 ] && ! grep -q lane_stub $d/calls.txt && [ -f $d/W19_newchart_not_run.txt ]"
echo "failures: $fails"
exit $fails
