#!/bin/bash
# #1235 judge control on dh610: the trueres of #1222's stored iterates, then check_1235.py control and its two mutations (each must exit 1).
. /home/nathan/Source/choptuik-large-d-raw/I1235-dh610/env_1235.sh
bash $R/control_d10000.sh || { echo "control trueres failed rc $?" > $R/control/check.txt; exit 1; }
cd $R
{
  for m in seqt0 at; do python3 -I check_1235.py control --mutate $m > $R/control/mutate_$m.out 2>&1; echo "mutation $m rc $? (must be 1)"; done
  python3 -I check_1235.py control
  echo "control rc $?"
} > $R/control/check_all.txt 2>&1
# the last line of check.txt is PASS only if the plain check passed and both mutations failed
if grep -q "^mutation seqt0 rc 1" $R/control/check_all.txt && grep -q "^mutation at rc 1" $R/control/check_all.txt && grep -q "^control rc 0" $R/control/check_all.txt; then
  { cat $R/control/check_all.txt; echo PASS; } > $R/control/check.txt
else
  { cat $R/control/check_all.txt; echo FAIL; } > $R/control/check.txt
fi
tail -1 $R/control/check.txt
