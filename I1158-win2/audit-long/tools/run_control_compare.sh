#!/bin/bash
# run_control_compare.sh: control_compare.py on this batch's results at main (the first try of run_checks.sh had no AUDIT_CHECKOUT set:
# audit_run_win could not import step5_compare; kept as checks/control_compare__first_try_no_env.out)
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
cd $L/tools && C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u control_compare.py units_w.py D:/choptuik-i1098-raw-live/I1158-win2/audit-long --stored=D:/choptuik-i1158w/solver/proof > $L/checks/control_compare.out 2>&1
echo "control_compare.py $?" >> $L/checks/exit_codes.txt
touch $L/checks/control_compare.done
