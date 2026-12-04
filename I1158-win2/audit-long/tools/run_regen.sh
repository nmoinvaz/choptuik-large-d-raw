#!/bin/bash
# run_regen.sh: t5's order of 4 Dec 2026 (after #1158's row): the 14 units of units_w.py rerun with the code of the branch wip/i1158-long,
# which is origin/main 24430df0, so that the stored files can be regenerated from it. Same units and commands, --timeout=86400 (the units'
# own caps apply), BelowNormal, --jobs=6 (JOBS), WMI. Work copy = git archive of solver at that commit; the stored files compared with
# are the branch worktree's. Output: ../long-regen/{results,new}; long_regen.done when the runner returns.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work2 AUDIT_CHECKOUT=D:/choptuik-i1158-long/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
L=/d/choptuik-i1098-raw-live/I1158-win2
cd $L/audit-long/tools || exit 1
[ "$(git -C /d/choptuik-i1158-long rev-parse --short=8 HEAD)" = 24430df0 ] || { echo "STOP: D:/choptuik-i1158-long is not at 24430df0"; exit 2; }
[ -z "$(git -C /d/choptuik-i1158-long status --short | head -1)" ] || { echo "STOP: the worktree is not clean"; exit 2; }
[ -e $L/long-regen/long_regen.done ] && { echo "STOP: long_regen.done exists"; exit 2; }
echo "$(date -u '+%F %T') UTC start: regeneration, 14 units, --jobs=${JOBS:-6}, code $(git -C /d/choptuik-i1158-long rev-parse HEAD)"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=${JOBS:-6} --timeout=86400 --out=D:/choptuik-i1098-raw-live/I1158-win2/long-regen
echo "$(date -u '+%F %T') UTC runner exit $?"
touch $L/long-regen/long_regen.done
