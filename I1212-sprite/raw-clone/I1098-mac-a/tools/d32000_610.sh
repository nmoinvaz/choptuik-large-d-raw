#!/bin/bash
# #1098 far points on dh610 (coordinator, 2026-11-29): D 32000 in place of D 50000, whose residual cost grows steeply
# past ks 21000 at a 125 (I1098-dh610/ladder/kstime). No held solve: the guess goes straight to far_point2.sh. A patched
# start is 1e-7 from converged and its first inner solve converges in 3-4 steps (D 8000, 10000, 20000), so a guess near
# 1e-12 needs no separate held solve.
#   1. form_s_lastnode.py guess, degree 2 in 1/n from #1088's held states at D 5657, 10000 and 20000 (the source set of
#      #1088's D 50000; I1088-mm5/L50000/inputs, blob-checked), carried outward to D 32000's L = 20 node x_l
#      0.7068857619928604, a = n/400 = 79.995, ks 33000, kc 250. Stop rule (#1088's): the guess's largest block max |F|
#      (its meta guess_blocks) at most 1e-9.
#   2. far_point2.sh (raw TC) from that guess, placed in OUT/start/: gate from ks0 33000, patch_held2.py for 5-13 and the
#      tail's 13-21, releases, tail, k*.
#
#     TC=<raw commit of far_point2.sh> [THREADS=18] d32000_610.sh      (detached: systemd-run --user)
{
W=/home/nathan/Source/choptuik-large-d-1088a
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
O=$LV/I1098-dh610/ladder/D32000
G=$O/guess
export HP=$W/hp_z SITE=$W/site_z PY=$(cat $W/python_path) COMMIT=c21ba40d
TH=${THREADS:-18}
[ -n "$TC" ] || { echo "TC is not set"; exit 1; }
mkdir -p $G/inputs $O/start
git -C $LV fetch -q origin || exit 3
SRC=
for f in lastnode_D5656.8542_step_chord0.npz:61f776a24e1165643ab21ac44662fcaaddd68831 \
         D10000_converged_step.npz:f4cd82c0e85b9873f16be13739fc0c3b0742c8d7 \
         lastnode_D20000.0000.npz:0ec5aba927a9475f7d13e96e9c736a923f5c9051; do
  q=$G/inputs/${f%%:*}
  [ -s $q ] || git -C $LV show origin/main:I1088-mm5/L50000/inputs/${f%%:*} > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "input ${f%%:*}: blob differs"; exit 4; }
  SRC=$SRC${SRC:+,}$q
done
GS=$G/guess_D32000.0000.npz
date -u "+start %Y-%m-%d %H:%M:%S UTC: D 32000's guess, then far_point2.sh (raw $TC)" >> $O/d32000.log
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
if [ ! -s $GS ]; then
  PYTHONPATH=$SITE nice -n 10 timeout 3h $PY -u form_s_lastnode.py guess $G --D 32000 --states_s "$SRC" \
    --xl 0.7068857619928604 --mob 79.995 --ks 33000 --kc 250 --deg 2 --threads $TH > $G/guess.log 2>&1
  echo "guess rc $? $(date -u +%H:%M:%S)" >> $O/d32000.log
fi
[ -s $GS ] || { echo "job rc 3 (no guess) $(date -u +%H:%M:%S)" >> $O/d32000.log; exit 3; }
H=$(PYTHONPATH=$SITE:$HP $PY -c "from octo_corrector import load_o; z, m = load_o('$GS'); print(max(m['guess_blocks']))")
echo "guess's largest block max |F| (meta guess_blocks): ${H:-not found} (bar 1e-9)" >> $O/d32000.log
$PY -c "import sys; sys.exit(0 if float('${H:-1}') <= 1e-9 else 1)" || { echo "job rc 5 (guess over the bar) $(date -u +%H:%M:%S)" >> $O/d32000.log; exit 5; }
cp $GS $O/start/
B=$(git -C $LV hash-object --no-filters $O/start/guess_D32000.0000.npz)
git -C $LV show $TC:I1098-mac-a/tools/far_point2.sh > $O/far_point2.sh
echo "far_point2.sh (blob $(git -C $LV hash-object --no-filters $O/far_point2.sh)) from the guess, blob $B $(date -u +%H:%M:%S)" >> $O/d32000.log
TC=$TC W=$W LV=$LV HP=$HP SITE=$SITE PY=$PY COMMIT=$COMMIT THREADS=$TH \
  bash $O/far_point2.sh 32000 I1098-dh610/ladder/D32000/guess/guess_D32000.0000.npz $B 33000 $O
r=$?
echo "far_point2 rc $r $(date -u +%H:%M:%S)" >> $O/d32000.log
exit $r
}
