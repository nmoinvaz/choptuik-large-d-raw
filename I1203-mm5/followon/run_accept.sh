#!/bin/bash
# step 4 of a follow-on D: acceptance of M' 96 and M' 128 (both groups in one call), then the five controls on the same real records.
# Arguments: OUT_DIR (the D's folder). The d1072 control is control_I1083_four_out.jsonl beside this script (#1072's D_out record,
# pivot ratio 3.22e-37, copied from raw I1083-dh370/four_out.jsonl). A control counts as fired only with rc 1, a FAIL line and no traceback.
O=$1; H=$(cd "$(dirname "$0")" && pwd); A=$H/../pilot/accept_step3m.py
cd $O
F="step2/scanA_m96.jsonl step2/scanB_m96.jsonl step2/root_m96.jsonl step3/root_m128.jsonl"
MUTS="d1072 secondflip rootout gamma fout"
# where D_out passed the gate in scan A its root was searched (run_root_both_m96.sh): check 5 then compares it with D_m's, and --mutate=dout must fail it
[ -f step2/root_both_m96.jsonl ] && F="$F step2/root_both_m96.jsonl" && MUTS="$MUTS dout"
mkdir -p accept
python3 -I $A check $F > accept/check.txt 2>&1; echo "check rc $?"
bad=0
for m in $MUTS; do
  python3 -I $A check $F --mutate=$m --control=$H/control_I1083_four_out.jsonl > accept/check_mutate_$m.txt 2>&1; rc=$?
  if [ $rc = 1 ] && grep -q '^  FAIL' accept/check_mutate_$m.txt && ! grep -q Traceback accept/check_mutate_$m.txt; then echo "--mutate=$m rc 1 fired ($(grep -c '^  FAIL' accept/check_mutate_$m.txt) FAIL lines)"; else echo "--mutate=$m rc $rc NOT FIRED"; bad=1; fi
done
echo "controls: $([ $bad = 0 ] && echo ALL AS STATED || echo A CONTROL DID NOT BEHAVE)"
exit $bad
