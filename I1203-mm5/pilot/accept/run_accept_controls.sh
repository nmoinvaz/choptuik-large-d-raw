#!/bin/bash
# the acceptance script's own checks: planted selftest and its controls, then the real stored records of win2's D 3.044375
# M' 96 root (I1078-win2/scan_m96.jsonl + 4_root_m96_6.25_6.50.jsonl) and #1072's D_out record (I1083-dh370/four_out.jsonl)
# as the control that must fail check 2. Arguments: DIR (holds the copies of those raw files).
# A control counts as fired only when it exits 1 AND its output has a FAIL line and no traceback (a missing file also exits 1).
cd "$(dirname "$0")/.."
D=$1
bad=0
fired() {  # file rc
  if [ "$2" = 1 ] && grep -q '^  FAIL' "$1" && ! grep -q Traceback "$1"; then echo "  fired ($(grep -c '^  FAIL' "$1") FAIL line(s))"; else echo "  NOT FIRED"; bad=1; fi
}
for m in "" d1072 secondflip rootout gamma fout dout; do
  f=accept/selftest${m:+_mutate_$m}.txt
  python3 -I accept_step3m.py selftest ${m:+--mutate=$m} > $f 2>&1; rc=$?; echo "selftest ${m:+--mutate=$m} rc $rc"
  if [ -n "$m" ]; then fired $f $rc; elif [ $rc != 0 ] || grep -q Traceback $f; then echo "  CLEAN RUN FAILED"; bad=1; fi
done
f=accept/win2_D3.0444_m96.txt
python3 -I accept_step3m.py check $D/scan_m96.jsonl $D/4_root_m96_6.25_6.50.jsonl > $f 2>&1; rc=$?; echo "check win2 M' 96 rc $rc"
if [ $rc != 0 ] || grep -q Traceback $f; then echo "  CLEAN RUN FAILED"; bad=1; fi
for m in d1072 secondflip rootout gamma fout; do
  f=accept/win2_D3.0444_m96_mutate_$m.txt
  python3 -I accept_step3m.py check $D/scan_m96.jsonl $D/4_root_m96_6.25_6.50.jsonl --mutate=$m --control=$D/four_out.jsonl > $f 2>&1; rc=$?
  echo "check win2 M' 96 --mutate=$m rc $rc"; fired $f $rc
done
echo "controls: $([ $bad = 0 ] && echo ALL AS STATED || echo A CONTROL DID NOT BEHAVE)"
exit $bad
