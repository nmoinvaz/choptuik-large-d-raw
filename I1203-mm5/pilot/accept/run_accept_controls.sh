#!/bin/bash
# the acceptance script's own checks: planted selftest and its controls, then the real stored records of win2's D 3.044375
# M' 96 root (I1078-win2/scan_m96.jsonl + 4_root_m96_6.25_6.50.jsonl) and #1072's D_out record (I1083-dh370/four_out.jsonl)
# as the control that must fail check 2. Arguments: DIR (holds the copies of those raw files).
cd "$(dirname "$0")/.."
D=$1
for m in "" d1072 secondflip rootout gamma fout dout; do
  f=accept/selftest${m:+_mutate_$m}.txt
  python3 -I accept_step3m.py selftest ${m:+--mutate=$m} > $f; echo "selftest ${m:+--mutate=$m} rc $?"
done
f=accept/win2_D3.0444_m96.txt
python3 -I accept_step3m.py check $D/scan_m96.jsonl $D/4_root_m96_6.25_6.50.jsonl > $f; echo "check win2 M' 96 rc $?"
for m in d1072 secondflip rootout gamma fout; do
  f=accept/win2_D3.0444_m96_mutate_$m.txt
  python3 -I accept_step3m.py check $D/scan_m96.jsonl $D/4_root_m96_6.25_6.50.jsonl --mutate=$m --control=$D/four_out.jsonl > $f; echo "check win2 M' 96 --mutate=$m rc $?"
done
