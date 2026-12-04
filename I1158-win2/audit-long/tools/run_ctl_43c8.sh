#!/bin/bash
# run_ctl_43c8.sh: platform control for the pilot files. dh370 regenerated the xi0.2 pilot (and the stored pilot B) on Linux at 43c8c104
# with LOHNER_ORDER=24 (I1158-dh370/pilot_B_regen). The same unit at the same commit on Windows must give the same B and JSON if the
# pilot is platform-independent; if so, the difference between this batch's B and the stored one is the code since 43c8c104. Starts
# when 9 of the 14 regeneration units have a result (so that at most 6 run). Output ../long-regen/ctl_43c8c104/{results,new}.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work3 AUDIT_CHECKOUT=D:/choptuik-i1158-43c8/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
export LOHNER_ORDER=24
L=/d/choptuik-i1098-raw-live/I1158-win2
while [ "$(ls $L/long-regen/results 2>/dev/null | wc -l)" -lt 9 ]; do sleep 30; done
cd $L/audit-long/tools || exit 1
[ "$(git -C /d/choptuik-i1158-43c8 rev-parse --short=8 HEAD)" = 43c8c104 ] || { echo "STOP: not at 43c8c104"; exit 2; }
echo "$(date -u '+%F %T') UTC start: pilot xi0.2 at 43c8c104, LOHNER_ORDER=24"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=1 --timeout=86400 --only=w_lemma6a_pilot_xi0.2 --out=D:/choptuik-i1098-raw-live/I1158-win2/long-regen/ctl_43c8c104
echo "$(date -u '+%F %T') UTC runner exit $?"
touch $L/long-regen/ctl_43c8.done
