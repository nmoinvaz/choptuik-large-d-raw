#!/bin/bash
# acceptance of the D 3.05 M' 96 group: scan A, scan B and the bracket root; then the controls on the same real records.
# Argument: the I1083-dh370/four_out.jsonl file (#1072's D_out record, the control that must fail check 2).
cd "$(dirname "$0")/.."
F="step2/scanA_m96.jsonl step2/scanB_m96.jsonl step2/root_m96.jsonl"
python3 -I accept_step3m.py check $F > step2/accept_m96.txt 2>&1; echo "check rc $?"
for m in d1072 secondflip rootout gamma fout; do
  python3 -I accept_step3m.py check $F --mutate=$m --control=$1 > step2/accept_m96_mutate_$m.txt 2>&1; rc=$?
  if [ $rc = 1 ] && grep -q '^  FAIL' step2/accept_m96_mutate_$m.txt && ! grep -q Traceback step2/accept_m96_mutate_$m.txt; then echo "--mutate=$m rc 1 fired"; else echo "--mutate=$m rc $rc NOT FIRED"; fi
done
