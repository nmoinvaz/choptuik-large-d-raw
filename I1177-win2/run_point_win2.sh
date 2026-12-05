#!/bin/bash
# #1177 rerun on win2: one form-S point of the pilot's recipe (ladder_new.sh, tools of I1177-mm5 with the PYTHONPATH separator for Windows),
# seeded from the pilot's three nearest final states. usage: run_point_win2.sh D THREADS
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=$1; T=$2
R=C:/Users/nathan/Source/i1177-run
RB=/c/Users/nathan/Source/i1177-run
TOOLS=$RB/tools
export HP=D:/choptuik-i1177/hp SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe COMMIT=d40a9c62
export PYTHONDONTWRITEBYTECODE=1 KSTAR_CAP=${KSTAR_CAP:-12h}
SRC=$R/inputs_m32/release_ls_h13_D255.0550.npz,$R/inputs_m32/release_ls_h13_D258.0680.npz,$R/inputs_m32/release_ls_h13_D259.8994.npz   # the pilot's M 32 states (rls13); form_s_lastnode.py reads M 32 layouts only
RAWR=C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun      # a task folder of a raw-data clone: hp/raw_out.py refuses any other output path
RAWB=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun
O=$RAWR/D$D
OB=$RAWB/D$D
mkdir -p $OB
for pair in ladder_new.sh:3039e5b9b92dc98280a0e9e52b55f71a00b6165d kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $TOOLS/$f)" = "$b" ] || { echo "tool $f is not blob $b" >> $OB/job.log; exit 9; }
done
for pair in ladder_point2.sh:e0cf58809f062a6791e7d982369be5eaa57d97ad kstar_stage.sh:c524e441c6ea8deeb0416e12bcdd737e62363a85; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $RB/orig/$f)" = "$b" ] || { echo "original tool $f is not blob $b" >> $OB/job.log; exit 9; }
done
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $OB/job.log; exit 9; }
[ "$(git hash-object $HP/hp/ks_gate.py 2>/dev/null || git hash-object ${HP}/ks_gate.py)" = "a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7" ] || { echo "ks_gate.py not 3b3bfc60's" >> $OB/job.log; exit 9; }
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, D $D, threads $T, HP $HP (d40a9c62 + ks_gate 3b3bfc60), SITE $SITE, PY $PY, sources $SRC" >> $OB/job.log
bash $TOOLS/ladder_new.sh $D 146 $T $O $SRC 0.7 48 23
rc=$?
echo "job rc $rc $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $OB/job.log
exit $rc
}
