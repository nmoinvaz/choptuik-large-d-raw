#!/bin/bash
# rerun_when_free.sh UNIT_ID WAIT_ID...: waits until every WAIT_ID has a result (so that fewer than 6 units run), then runs the one unit
# UNIT_ID through audit_run_win.py (it has no result: the earlier one was moved to results_old/superseded/). Used for the b3_outer rerun.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
UID_=$1; shift
while true; do
  ok=1
  for w in "$@"; do [ -e $L/results/$w.json ] || ok=0; done
  [ $ok = 1 ] && break
  sleep 30
done
cd $L/tools
echo "$(date -u '+%F %T') UTC rerun of $UID_ starts"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=1 --timeout=86400 --only=$UID_ --out=D:/choptuik-i1098-raw-live/I1158-win2/audit-long
echo "$(date -u '+%F %T') UTC rerun of $UID_ done"
