#!/bin/bash
# step 4 of the pilot: acceptance of D 3.05 at M' 96 and M' 128 (both groups in one call), then the controls on the same real records.
# Argument: the I1083-dh370/four_out.jsonl file (#1072's D_out record, the control that must fail check 2).
cd "$(dirname "$0")"
F="step2/scanA_m96.jsonl step2/scanB_m96.jsonl step2/root_m96.jsonl step3/root_m128.jsonl"
python3 -I accept_step3m.py check $F > accept_pilot.txt 2>&1; echo "check rc $?"
bad=0
for m in d1072 secondflip rootout gamma fout; do
  python3 -I accept_step3m.py check $F --mutate=$m --control=$1 > accept_pilot_mutate_$m.txt 2>&1; rc=$?
  if [ $rc = 1 ] && grep -q '^  FAIL' accept_pilot_mutate_$m.txt && ! grep -q Traceback accept_pilot_mutate_$m.txt; then echo "--mutate=$m rc 1 fired ($(grep -c '^  FAIL' accept_pilot_mutate_$m.txt) FAIL lines)"; else echo "--mutate=$m rc $rc NOT FIRED"; bad=1; fi
done
echo "controls: $([ $bad = 0 ] && echo ALL AS STATED || echo A CONTROL DID NOT BEHAVE)"
