#!/bin/bash
# run_audit_long.sh: win2's batch of #1158's audit (the 34 files dh370 skipped as over 30 min): 14 units, 6 at a time, through
# audit_run_win.py; results/ and new/ go to the folder audit-long itself. audit.done when the runner returns.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
cd $L/tools || exit 1
[ "$(git -C /d/choptuik-i1158w rev-parse --short=8 HEAD)" = 983dd23b ] || { echo "STOP: D:/choptuik-i1158w is not at 983dd23b"; exit 2; }
[ -z "$(git -C /d/choptuik-i1158w status --short | head -1)" ] || { echo "STOP: the checkout is not clean"; exit 2; }
[ -e $L/audit.done ] && { echo "STOP: audit.done exists"; exit 2; }
echo "$(date -u '+%F %T') UTC start: 14 units, --jobs=6, checkout $(git -C /d/choptuik-i1158w rev-parse HEAD)"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=6 --timeout=86400 --out=D:/choptuik-i1098-raw-live/I1158-win2/audit-long
rc=$?
echo "$(date -u '+%F %T') UTC runner exit $rc"
touch $L/audit.done
exit 0
