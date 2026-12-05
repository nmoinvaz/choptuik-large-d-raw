#!/bin/bash
# #1177 below D 216 on win2: one form-S point of the pilot's recipe through tools_deg/ladder_new.sh, a copy of the pinned ladder_new.sh (blob 3039e5b9) with two edits:
# the guess's degree DEG (default 2) and STOP_AFTER=jump (exit after the converged jump). usage: run_point_deg.sh D THREADS NAME   with env SRC (comma-separated M 32 states),
# DEG (2 or 3), KMAX (23), STOP_AFTER (jump or empty). Output: $RAWR/NAME, a task folder of the raw clone (hp/raw_out.py refuses other paths).
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=$1; T=$2; NAME=$3
RB=/c/Users/nathan/Source/i1177-run
TOOLS=$RB/tools_deg
export HP=D:/choptuik-i1177/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe COMMIT=d40a9c62
export PYTHONDONTWRITEBYTECODE=1 KSTAR_CAP=${KSTAR_CAP:-12h}
RAWR=${RAWR:-C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/below216}
RAWB=${RAWB:-/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/below216}
export DEG=${DEG:-2} STOP_AFTER=${STOP_AFTER:-}
KMAX=${KMAX:-23}
[ -n "$SRC" ] || { echo "SRC not set"; exit 9; }
O=$RAWR/$NAME
OB=$RAWB/$NAME
mkdir -p $OB
# the copy minus its two edits is the pinned ladder_new.sh; the other tools are the pinned ones
python - "$TOOLS/ladder_new.sh" "$RB/tools_deg_reverted.sh" <<'EOF'
import sys
s = open(sys.argv[1], encoding='utf-8', newline='').read()
stop = '[ "${STOP_AFTER:-}" = jump ] && exit 0      # the degree test (#1177 below D 216): the guess and the jump only\n'
open(sys.argv[2], 'w', encoding='utf-8', newline='').write(s.replace("--deg ${DEG:-2}", "--deg 2").replace(stop, ""))
EOF
for pair in ladder_new.sh:ce3beb8a9cbcdbf6e3c2d719b6d609a9c2f12172 kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $TOOLS/$f)" = "$b" ] || { echo "tool $f is not blob $b" >> $OB/job.log; exit 9; }
done
[ "$(git hash-object $RB/tools_deg_reverted.sh)" = "3039e5b9b92dc98280a0e9e52b55f71a00b6165d" ] || { echo "ladder_new.sh less its two edits is not the pinned blob 3039e5b9" >> $OB/job.log; exit 9; }
for pair in ladder_point2.sh:e0cf58809f062a6791e7d982369be5eaa57d97ad kstar_stage.sh:c524e441c6ea8deeb0416e12bcdd737e62363a85; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $RB/orig/$f)" = "$b" ] || { echo "original tool $f is not blob $b" >> $OB/job.log; exit 9; }
  cmp -s $RB/orig/$f $TOOLS/$f || cmp -s $RB/tools/$f $TOOLS/$f || { echo "tool $f of tools_deg differs from tools" >> $OB/job.log; exit 9; }
done
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $OB/job.log; exit 9; }
[ "$(git hash-object $HP/ks_gate.py)" = "a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7" ] || { echo "ks_gate.py not 3b3bfc60's" >> $OB/job.log; exit 9; }
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, D $D, threads $T, DEG $DEG, KMAX $KMAX, STOP_AFTER '$STOP_AFTER', HP $HP (d40a9c62 + ks_gate 3b3bfc60), SITE $SITE, PY $PY, tools $TOOLS (ladder_new.sh blob ce3beb8a), sources $SRC" >> $OB/job.log
bash $TOOLS/ladder_new.sh $D 146 $T $O $SRC 0.7 48 $KMAX
rc=$?
echo "job rc $rc $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $OB/job.log
exit $rc
}
