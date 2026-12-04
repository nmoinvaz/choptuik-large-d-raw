#!/bin/bash
# run_la_numpy.sh: the same 14 units at main 983dd23b with DETLA_LA=numpy (la.py's old path: numpy linear algebra, libm pow; #1159 step 3),
# compared with main's stored files by the same compare code. With the run at flint (results/) and the run at 4d24b2c6 (old_4d24b2c6/),
# it separates the effect of the la switch from the other changes of main since 4d24b2c6. Output: la_numpy_main/{results,new}.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
export DETLA_LA=numpy
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
cd $L/tools || exit 1
[ "$(git -C /d/choptuik-i1158w rev-parse --short=8 HEAD)" = 983dd23b ] || { echo "STOP: D:/choptuik-i1158w is not at 983dd23b"; exit 2; }
[ -z "$(git -C /d/choptuik-i1158w status --short | grep -v '^??' | head -1)" ] || { echo "STOP: the checkout has changes"; exit 2; }
echo "$(date -u '+%F %T') UTC start: main with DETLA_LA=$DETLA_LA, 14 units, --jobs=${JOBS:-6}"
C:/Users/nathan/Source/venv-main1157/Scripts/python.exe -u audit_run_win.py units_w.py --jobs=${JOBS:-6} --timeout=86400 --out=D:/choptuik-i1098-raw-live/I1158-win2/audit-long/la_numpy_main
echo "$(date -u '+%F %T') UTC runner exit $?"
touch $L/la_numpy.done
