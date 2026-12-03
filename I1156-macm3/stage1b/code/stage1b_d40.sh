#!/bin/bash
# #1156 stage 1b diagnosis: D 40.020065 at dx 5e-5 in double-double, against the prediction on #1156
# (comment 7362507635); nice 10, capped at 3600 s (3700 s by alarm).
{
cd "$HOME/Source/i1156-probe" || exit 1
PY=$HOME/venv-i358/bin/python
echo "stage1b_d40 start $(date -u '+%Y-%m-%d %H:%M:%S')"
perl -e 'alarm shift; exec @ARGV or die' 3700 nice -n 10 "$PY" stage1b/code/ell_vac_dd.py run stage1b/runs/dd_D40_dx5e-5 \
  40.020065 5e-5 > stage1b/runs/dd_D40_dx5e-5.log 2>&1
echo "dd_D40_dx5e-5 exit $? $(date -u '+%H:%M:%S')"
echo "stage1b_d40 end $(date -u '+%Y-%m-%d %H:%M:%S')"
exit 0
}
