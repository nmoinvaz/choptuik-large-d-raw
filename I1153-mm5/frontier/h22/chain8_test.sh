#!/bin/bash
# chain8_test.sh : dry tests of chain8.sh with stub build and pilot scripts in fresh mktemp directories (no rm anywhere).
# Cases: (1) normal run, with KEEP exported to prove the build does not see it, and with lane B's stop file left alone; (2) the build gate fails (pilot skipped, note written);
# (3) control: a copy of chain8.sh without "env -u KEEP" must make case 1's assertion fail; (4) control: a stub pilot with a different Delta must change the printed difference.
REAL=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
PY=$HOME/Source/venv-1274/bin/python
fails=0
mk() {  # mk DIR : a test h22 directory
  local d=$1
  mkdir -p $d/W16 $d/trash
  echo "stop" > $d/lane_stop_B.txt
  echo '{"Delta_str": "2.0710374600000000"}' > $d/W16/nh31040625h22w_D3.010406_M320.json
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
echo "{\"Delta_str\": \"${NEWDELTA:-2.0710374644000000}\"}" > $OUT/nh31040625h22w_D3.010406_M320.json
EOF
}
run() {  # run DIR SCRIPT
  local d=$1 s=$2
  H=$d S=$d T="$PY -I $REAL/lane_tools.py" BSH=$d/build_stub.sh PJO=$d/pjo_stub.sh PROBE=$d/probe.txt HPQ=$d bash $s > $d/chain.out 2>&1
  echo $?
}
ck() { if eval "$2"; then echo "  ok   $1"; else echo "  FAIL $1"; fails=$((fails+1)); fi; }

echo "case 1: normal run (KEEP=1 exported)"
d=$(mktemp -d); mk $d
export KEEP=1; rc=$(run $d $REAL/chain8.sh); unset KEEP
ck "rc 0" "[ $rc -eq 0 ]"
ck "build saw KEEP unset" "grep -q '^KEEP=unset' $d/calls.txt"
ck "build got the four states W14 W13 W12 W11" "grep 'build_stub args' $d/calls.txt | grep -q 'W14.*W13.*W12.*W11'"
ck "build got D 3.01040625" "grep 'build_stub args' $d/calls.txt | grep -q ' 3.01040625 '"
ck "pilot got --tol 1e-26 and --threads 10 and --chord_max 30" "grep 'pjo_stub' $d/calls.txt | grep -q -e '--tol 1e-26' && grep 'pjo_stub' $d/calls.txt | grep -q -e '--threads 10' && grep 'pjo_stub' $d/calls.txt | grep -q -e '--chord_max 30'"
ck "difference written, 4.4e-9" "grep -q 'W16_newchart minus W16 4.4000' $d/W16_newchart/diff_to_W16.txt"
ck "lane B's stop file untouched" "[ -f $d/lane_stop_B.txt ]"
echo "case 2: build gate fails"
d=$(mktemp -d); mk $d
export BUILD_FAIL=1; rc=$(run $d $REAL/chain8.sh); unset BUILD_FAIL
ck "rc 0, no pilot" "[ $rc -eq 0 ] && ! grep -q pjo_stub $d/calls.txt"
ck "note written" "[ -f $d/W16_newchart_not_run.txt ]"
echo "case 3: control, chain8 without env -u KEEP must trip case 1's KEEP assertion"
d=$(mktemp -d); mk $d
cp $REAL/chain8.sh $d/chain8_mut.sh
$PY -I - $d/chain8_mut.sh <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
assert s.count('env -u KEEP ') == 1
open(p, 'w').write(s.replace('env -u KEEP ', ''))
EOF
export KEEP=1; rc=$(run $d $d/chain8_mut.sh); unset KEEP
ck "mutant leaks KEEP to the build (so the case 1 assertion can fail)" "! grep -q '^KEEP=unset' $d/calls.txt"
echo "case 4: control, another pilot Delta changes the difference"
d=$(mktemp -d); mk $d
export NEWDELTA=2.0710374660000000; rc=$(run $d $REAL/chain8.sh); unset NEWDELTA
ck "difference 6.0e-9, not 4.4e-9" "grep -q 'W16_newchart minus W16 6.0000' $d/W16_newchart/diff_to_W16.txt && ! grep -q 'minus W16 4.4000' $d/W16_newchart/diff_to_W16.txt"
echo "failures: $fails"
exit $fails
