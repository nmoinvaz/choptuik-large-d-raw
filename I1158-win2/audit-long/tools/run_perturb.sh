#!/bin/bash
# run_perturb.sh: units_perturb.py (one unit) at main, flint mode; output perturb_ctl/{results,new}
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
cd $L/tools || exit 1
echo "$(date -u '+%F %T') UTC start: perturb control"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_perturb.py --jobs=1 --timeout=86400 --out=D:/choptuik-i1098-raw-live/I1158-win2/audit-long/perturb_ctl
echo "$(date -u '+%F %T') UTC runner exit $?"
touch $L/perturb.done
