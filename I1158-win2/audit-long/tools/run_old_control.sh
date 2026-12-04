#!/bin/bash
# run_old_control.sh: the same 14 units on the code of 4d24b2c6 (the commit before 1f88b37a, "la.py: the --la=flint|numpy switch", #1159 step 3)
# in D:\choptuik-i1158o, work copy D:\choptuik-i1158-audit-work-old; compared with main's stored files (the 34 are the same files at both
# commits except lemma6a_pilot_M3_B.json, one line). step5_compare comes from main's checkout. Output: old_4d24b2c6/{results,new}.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work-old AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
cd $L/tools || exit 1
[ "$(git -C /d/choptuik-i1158o rev-parse --short=8 HEAD)" = 4d24b2c6 ] || { echo "STOP: D:/choptuik-i1158o is not at 4d24b2c6"; exit 2; }
echo "$(date -u '+%F %T') UTC start: old-code control, 14 units, --jobs=${JOBS:-4}"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=${JOBS:-4} --timeout=86400 --out=D:/choptuik-i1098-raw-live/I1158-win2/audit-long/old_4d24b2c6
echo "$(date -u '+%F %T') UTC runner exit $?"
touch $L/old_control.done
