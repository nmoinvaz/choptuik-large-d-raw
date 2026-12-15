#!/bin/bash
# handover_b3_test.sh : controls for handover_b3.sh, all in a fresh temp directory with a fake old lane (sleep) and a fake pilot (sleep), on W8's real
# json (point 9, Delta - Delta0 -3.527637e-9). Cases: (1) yes: old lane killed, check written yes, stub lane_b3 started with B 10 11; (2) a wrong
# Delta0 makes the check say no: lane_stop_B written, stub not started; (3) a wrong command line: nothing killed; (4) a pilot that is not running:
# nothing killed. Exits 1 if any case is misjudged.
H=$HOME/Source/raw-1274/I1153-mm5/frontier/h22
W=$(mktemp -d) || exit 2
bad=0
cat > $W/stub.sh <<'EOF'
#!/bin/bash
echo "stub lane_b3 started with: $*" >> $LANE_PROBE
EOF
export LANE_PROBE=$W/probe.txt
echo "job rc 0" > $W/run.out
mk() { sleep 300 & OLD=$!; sleep ${1:-8} & PIL=$!; sleep 0.3; }
common() { N=9 RUNLOG=$W/run.out CHK=$W/check.txt LANE_B3=$W/stub.sh KILLCMD_MATCH="${MATCH:-sleep 300}" LANE_STOP_B=$W/stopB.txt "$@"; }

echo "== case 1: yes"
rm -f $W/check.txt $W/stopB.txt; mk 8
common bash $H/handover_b3.sh $OLD $PIL; rc=$?
st=$(ps -p $OLD -o stat= 2>/dev/null | tr -d ' ')
[ $rc -eq 0 ] && [ -z "$st" ] && grep -q "^yes" $W/check.txt && grep -q "stub lane_b3 started with: B 10 11" $W/probe.txt && [ ! -f $W/stopB.txt ] && echo "ok        case 1" || { echo "MISJUDGED case 1 rc $rc old '$st' check '$(cat $W/check.txt)'"; bad=1; }

echo "== case 2: wrong Delta0 -> no"
rm -f $W/check.txt $W/stopB.txt; : > $W/probe.txt; mk 8
D0=$(~/Source/venv-1274/bin/python -I $H/lane_tools.py d0 9); BAD=$(~/Source/venv-1274/bin/python -I -c "from decimal import Decimal; print(Decimal('$D0') + Decimal('1e-9'))")
D0_OVERRIDE=$BAD common bash $H/handover_b3.sh $OLD $PIL; rc=$?
[ $rc -eq 1 ] && grep -q "^no" $W/check.txt && [ -f $W/stopB.txt ] && ! grep -q "stub lane_b3" $W/probe.txt && echo "ok        case 2" || { echo "MISJUDGED case 2 rc $rc check '$(cat $W/check.txt)'"; bad=1; }

echo "== case 3: wrong command line"
rm -f $W/check.txt $W/stopB.txt; : > $W/probe.txt; mk 5
MATCH="sleep 301" common bash $H/handover_b3.sh $OLD $PIL; rc=$?
st=$(ps -p $OLD -o stat= 2>/dev/null | tr -d ' ')
[ $rc -eq 1 ] && [ -n "$st" ] && ! grep -q "stub lane_b3" $W/probe.txt && echo "ok        case 3" || { echo "MISJUDGED case 3 rc $rc old '$st'"; bad=1; }
kill $OLD 2>/dev/null

echo "== case 4: pilot not running"
rm -f $W/check.txt $W/stopB.txt; : > $W/probe.txt; mk 0.1; sleep 1
common bash $H/handover_b3.sh $OLD $PIL; rc=$?
st=$(ps -p $OLD -o stat= 2>/dev/null | tr -d ' ')
[ $rc -eq 1 ] && [ -n "$st" ] && ! grep -q "stub lane_b3" $W/probe.txt && echo "ok        case 4" || { echo "MISJUDGED case 4 rc $rc old '$st'"; bad=1; }
kill $OLD 2>/dev/null

echo "temp dir $W (not removed)"
[ $bad -eq 0 ] && echo "all cases judged as expected" || echo "SOME CASE MISJUDGED"
exit $bad
