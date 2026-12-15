#!/bin/bash
# chain9_test.sh : dry tests of chain9.sh in fresh mktemp directories with a stub lane script (no rm anywhere).
# Cases: (1) chain8 ended, stop file there: stop file renamed, lane B started with "B 10 24"; (2) global lane_stop.txt present: nothing started, stop file kept;
# (3) lane_stop_B.txt missing: nothing started; (4) chain8 not yet ended: nothing started within 3 s, then started once "chain8 rc" is written; (5) control: a copy of chain9.sh
# without the global-stop check must start lane B in case 2's setup, so case 2's assertion can fail.
REAL=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
fails=0
mk() { local d=$1; echo stop > $d/lane_stop_B.txt; cat > $d/lane_stub.sh <<'EOF'
#!/bin/bash
echo "lane_stub args: $*" >> "$(dirname "$0")/calls.txt"
EOF
}
run() { local d=$1 s=$2; H=$d LANEB=$d/lane_stub.sh C8OUT=$d/chain8.out PROBE=$d/probe.txt bash $s > $d/chain.out 2>&1; echo $?; }
ck() { if eval "$2"; then echo "  ok   $1"; else echo "  FAIL $1"; fails=$((fails+1)); fi; }
echo "case 1: normal"
d=$(mktemp -d); mk $d; echo "chain8 rc 0 06:50:00" > $d/chain8.out
rc=$(run $d $REAL/chain9.sh)
ck "rc 0" "[ $rc -eq 0 ]"
ck "stop file renamed" "[ ! -f $d/lane_stop_B.txt ] && [ -f $d/lane_stop_B_W16_newchart.txt ]"
ck "lane B started with B 10 24" "grep -q 'lane_stub args: B 10 24' $d/calls.txt"
ck "lane_B5.out has the rc line" "grep -q '^lane B5 rc 0' $d/lane_B5.out"
echo "case 2: global stop file present"
d=$(mktemp -d); mk $d; echo "chain8 rc 0 06:50:00" > $d/chain8.out; echo x > $d/lane_stop.txt
rc=$(run $d $REAL/chain9.sh)
ck "rc 1, nothing started, stop file kept" "[ $rc -eq 1 ] && [ ! -f $d/calls.txt ] && [ -f $d/lane_stop_B.txt ]"
echo "case 3: lane_stop_B.txt missing"
d=$(mktemp -d); mk $d; echo "chain8 rc 0 06:50:00" > $d/chain8.out; mv $d/lane_stop_B.txt $d/elsewhere.txt
rc=$(run $d $REAL/chain9.sh)
ck "rc 1 and nothing started" "[ $rc -eq 1 ] && [ ! -f $d/calls.txt ]"
echo "case 4: chain8 not yet ended"
d=$(mktemp -d); mk $d; echo "chain8: running" > $d/chain8.out
( H=$d LANEB=$d/lane_stub.sh C8OUT=$d/chain8.out PROBE=$d/probe.txt bash $REAL/chain9.sh > $d/chain.out 2>&1 ) &
bg=$!
sleep 3
ck "nothing started after 3 s" "[ ! -f $d/calls.txt ] && [ -f $d/lane_stop_B.txt ]"
echo "chain8 rc 0 06:51:00" >> $d/chain8.out
wait $bg
ck "started after chain8 rc" "grep -q 'lane_stub args: B 10 24' $d/calls.txt"
echo "case 5: control, chain9 without the global-stop check must start lane B in case 2's setup"
d=$(mktemp -d); mk $d; echo "chain8 rc 0 06:50:00" > $d/chain8.out; echo x > $d/lane_stop.txt
cp $REAL/chain9.sh $d/chain9_mut.sh
~/Source/venv-1274/bin/python -I - $d/chain9_mut.sh <<'EOF'
import sys
p = sys.argv[1]; s = open(p).read()
a = '[ -f $H/lane_stop.txt ] && { log "chain9: global lane_stop.txt present; lane B not restarted"; exit 1; }\n'
assert s.count(a) == 1
open(p, 'w').write(s.replace(a, ''))
EOF
rc=$(run $d $d/chain9_mut.sh)
ck "mutant starts lane B (so the case 2 assertion can fail)" "[ -f $d/calls.txt ]"
echo "failures: $fails"
exit $fails
