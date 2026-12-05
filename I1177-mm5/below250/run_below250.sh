#!/bin/bash
# #1177 step 2: one form-S full solve below D 250 by the pilot's recipe (tools/ladder_new.sh, as tools/run_point.sh runs
# it), the guess's three sources given by the caller, the output under below250/D<D>/.
#
#     bash run_below250.sh D THREADS SRC1,SRC2,SRC3          (SRC: the three nearest M 32 states, comma-separated)
#
# Same blob checks as tools/run_point.sh (the four tools, HP at d40a9c62, ks_gate.py 3b3bfc60's), exit 9 on a mismatch.
{
D=$1; T=$2; SRC=$3
R=$HOME/Source/raw-i1177/I1177-mm5
TOOLS=$R/tools
export HP=$HOME/Source/choptuik-1087/hp SITE=$HOME/Source/fastmul7-site PY=$HOME/venv-314/bin/python COMMIT=d40a9c62
export KSTAR_CAP=${KSTAR_CAP:-12h}
[ -n "$D" ] && [ -n "$T" ] && [ "$(echo "$SRC" | tr ',' '\n' | wc -l | tr -d ' ')" = 3 ] || { echo "usage: run_below250.sh D THREADS S1,S2,S3"; exit 1; }
for s in $(echo "$SRC" | tr ',' ' '); do [ -s "$s" ] || { echo "no source state $s"; exit 1; }; done
O=$R/below250/D$D
mkdir -p $O
for pair in ladder_new.sh:3039e5b9b92dc98280a0e9e52b55f71a00b6165d ladder_point2.sh:e0cf58809f062a6791e7d982369be5eaa57d97ad \
    kstar_stage.sh:c524e441c6ea8deeb0416e12bcdd737e62363a85 kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693; do
  f=${pair%%:*}; b=${pair##*:}
  [ "$(git hash-object $TOOLS/$f)" = "$b" ] || { echo "tool $f is not blob $b" >> $O/job.log; exit 9; }
done
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $O/job.log; exit 9; }
[ "$(git hash-object $HP/ks_gate.py)" = "a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7" ] || { echo "ks_gate.py not 3b3bfc60's" >> $O/job.log; exit 9; }
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, D $D, threads $T, HP $HP (d40a9c62 + ks_gate 3b3bfc60), SITE $SITE, sources $SRC" >> $O/job.log
bash $TOOLS/ladder_new.sh $D 146 $T $O $SRC 0.7 48 23
rc=$?
echo "job rc $rc $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $O/job.log
exit $rc
}
