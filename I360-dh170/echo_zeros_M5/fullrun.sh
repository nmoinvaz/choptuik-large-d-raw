#!/bin/bash
# fullrun.sh: the full order-22 C2 box at the second M = 5 zero with the fixed centre (certify_M2_lohner.py sha256 below),
# then d2check, d2check --mutate=fd, certify_M2_lohner's selftest and the sets check with the new box, each rc in steps/fix_*.rc.
# Restartable: certify_M2.py box resumes from <out>.ckpt.
. /home/nathan/Source/out-360s5/env.sh
SHA=fe66dd204d97f7b6510a7b336dbc64287fd06ccb04c3c2cb0fe3843f54e2e421
RAW=/home/nathan/Source/choptuik-large-d-raw-360s5
NEW=$OUT/boxes/box_M5_s2b_1e-16_fix.json
have=$(sha256sum $WT/solver/proof/certify_M2_lohner.py | cut -d' ' -f1)
[ "$have" = "$SHA" ] || { echo "sha256 mismatch: $have"; exit 3; }
{ date -u +'start %F %T'; echo "certify_M2_lohner.py sha256 $have"; sha256sum $WT/solver/proof/certify_M2.py; git -C $WT log --oneline -1
  $PY -c "import flint; print('python-flint', flint.__version__, 'FLINT', flint.__FLINT_VERSION__)"; echo "NTAY $CERTIFY_M_NTAY NJAC $CERTIFY_M_NJAC"
} > $OUT/boxes/box_M5_s2b_1e-16_fix.env
[ "$CERTIFY_M_NJAC" = 22 ] || { echo "NJAC must be 22"; exit 4; }
$PY certify_M2.py box 5 --chart=$OUT/boxes/chart_M5_s2b.json --h=1e-16 --w=1e-24,1e-25 --out=$NEW --log=${NEW%.json}.log
rc=$?; echo $rc > $OUT/steps/fix_box.rc; [ $rc = 0 ] || exit $rc
jq -c '.orders' $NEW > $OUT/steps/fix_orders.txt
FD=data/A_M2_fd_M5_s2b.json
$PY certify_M2.py d2check --box=$NEW --fd=$FD > $OUT/logs/fix_d2check.log 2>&1; echo $? > $OUT/steps/fix_d2check.rc
$PY certify_M2.py d2check --box=$NEW --fd=$FD --mutate=fd > $OUT/logs/fix_d2check_fd.log 2>&1; echo $? > $OUT/steps/fix_d2check_fd.rc
$PY certify_M2_lohner.py selftest > $OUT/logs/fix_selftest.log 2>&1; echo $? > $OUT/steps/fix_selftest.rc
$PY $OUT/sets_on_new.py $NEW $RAW --selftest > $OUT/logs/fix_sets.log 2>&1; echo $? > $OUT/steps/fix_sets.rc
date -u +'all done %F %T'; head -c 300 $OUT/steps/fix_*.rc
