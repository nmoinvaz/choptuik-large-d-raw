#!/bin/bash
# run_mut_rerun.sh: the two mutated M = 5 box units at main again, with --timeout=86400 (the first run of the batch had the runner's default cap of 1800 s
# on every unit, whatever its own limit: both were killed at 1800 s; kept in results_old/superseded/). audit.done is not touched.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
cd $L/tools || exit 1
echo "$(date -u '+%F %T') UTC start: the two mutated box units at main, --timeout=86400"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=2 --timeout=86400 --only=w_A_M2_box_M5_1e-10_mut_w0,w_A_M2_box_M5_1e-10_mut_chart --out=D:/choptuik-i1098-raw-live/I1158-win2/audit-long
echo "$(date -u '+%F %T') UTC runner exit $?"
touch $L/mut_rerun.done
