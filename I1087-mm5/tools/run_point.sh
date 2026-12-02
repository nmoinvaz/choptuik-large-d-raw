#!/bin/bash
# #1087: one full solve by the #1098 ladder recipe (ladder_new.sh, the tools beside this script, pinned by blob), on mm5
#     run_point.sh D THREADS
{
D=$1; T=$2
R=$HOME/Source/raw-i1087/I1087-mm5
TOOLS=$R/tools
export HP=$HOME/Source/choptuik-1087/hp SITE=$HOME/Source/fastmul7-site PY=$HOME/venv-314/bin/python COMMIT=d40a9c62
export KSTAR_CAP=${KSTAR_CAP:-12h}
SRC=$R/inputs/D250_h31.npz,$R/inputs/D300_h31.npz,$R/inputs/D360_h23.npz
O=$R/D$D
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
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $O/job.log
exit
}
