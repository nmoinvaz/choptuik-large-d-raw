#!/bin/sh
# compares the M = 1 output of the original n0_inner.py (base/) with the one of the edited file, every field but the timings
B=$HOME/out364f/base
for f in run; do
  jq 'del(.rows[].sec)' $B/${f}_orig.json > $B/${f}_orig.nosec.json
  jq 'del(.rows[].sec)' $B/${f}_new.json > $B/${f}_new.nosec.json
  cmp $B/${f}_orig.nosec.json $B/${f}_new.nosec.json && echo "run JSON: identical, byte for byte (timings removed)"
done
grep -v "^Tue\|^exit" $B/check_orig.log > $B/check_orig.txt
grep -v "^Tue\|^exit" $B/check_new.log > $B/check_new.txt
diff $B/check_orig.txt $B/check_new.txt && echo "check log: identical"
sed "s/, [0-9.]* s\]/]/" $B/run_orig.log | grep -v "^Tue\|^exit" > $B/run_orig.txt
sed "s/, [0-9.]* s\]/]/" $B/run_new.log | grep -v "^Tue\|^exit" > $B/run_new.txt
diff $B/run_orig.txt $B/run_new.txt && echo "run log: identical (steps, timings removed)"
