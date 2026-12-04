#!/bin/bash
# run_ctl.sh: the planted controls (units_ctl.py) through audit_run_win.py, out: validation/ ; each must report `differs`.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
cd /d/choptuik-i1098-raw-live/I1158-win2/audit-long/tools
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe audit_run_win.py units_ctl.py --jobs=3 --out=../validation
echo "controls done $(date -u '+%F %T') UTC"
