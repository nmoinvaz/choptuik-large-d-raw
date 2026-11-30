#!/bin/bash
# #1098 far points, version 3 (coordinator, 2026-11-29): version 2 with every release by Newton-Krylov
# (--inner nk --target nk, #1117), so HP is a checkout of wip/i1117-nk-fastmul7 (16166226) with 3b3bfc60's
# ks_gate.py, over a kernel with 5.2.0's tiling (#1122's build A). Version 2's header follows.
# #1098 far points, version 2 (coordinator, 2026-11-28): one ladder point past D 8000 by the ladder's stages (ladder_point2.sh's
# options), started from #1088's held solve at that D (START, blob BLOB; its last node at its own L = 20, a = n/400,
# harmonics 5-13 held) in place of the ladder's jump, which would re-solve the same held system at ks 1.5 n + 20:
#   0. the start state at kc 260 (variant_state.py kc+10 from #1088's kc 250, whose kc + 20 tail check moved F by 0);
#   1. ks_gate.py's downward gate from KS0, step 100, bar 1e-64 (the gated ks was n + 602 to n + 636 at D 4628, 5555,
#      6666 and 8000), then the state at the gated ks (variant_state.py ks=);
#   2. patch_held2.py: p1's held harmonics 5-13 set to a degree-3 fit in 1/n to the released M 32 states at D 4000,
#      4628, 6666 and 8000 (each blob-checked), so each release starts within about 1e-14 of its value, not 1e-8;
#   3. release_ls h5..h11 (tol 1e-36) and h13 (tol 1e-48, ddelta 1e-25) at M 32;
#   4. resample_m.py to M 48, its harmonics 13-21 set by patch_held2.py to a degree-3 fit to the final M 48 states at
#      D 4628, 5555, 6666 and 8000 (at D 8000 a fit to D 3214-6666 gave its final h13-h19 to 4e-17 or better, where the
#      resampled start is off by 1e-12 to 7e-11; h23, about 1e-52, is left at zero), then the tail h13..h23 (qq, od, tol
#      1e-48, ddelta 1e-25). Version 1's folders are kept: a tail begun from an unpatched start is moved to tail_v1;
#   5. kmax_rule.py, then kstar_stage.sh under hold_timeouts.sh (CAP 40 h on its 3 h re-converge limit).
# THREADS threads (12 by default), nice 10. A stage whose final state exists is kept on a restart. Stop rules: a pilot
# watchdog ends the release when h5's first harmonic Jacobian is not logged PILOT_H hours after it starts (6 by
# default); timeouts of 12 h (gate), 150 h (h5-h11), 80 h (h13) and 150 h (tail); release_ls's own floor rules. The
# last act writes "job rc N" to OUT/run.log.
#
#     TC=<raw commit> W=.. LV=.. HP=.. SITE=.. PY=.. COMMIT=.. [THREADS=12] [PILOT_H=6] far_point2.sh D START BLOB KS0 OUT
#         (START: the raw path of #1088's state; OUT: a folder in LV; detached: systemd-run --user)
{
D=$1; SP=$2; BLOB=$3; KS0=$4; O=$5
TH=${THREADS:-12}
DF=$(printf "%.4f" $D)
[ -n "$TC" ] && [ -n "$W" ] && [ -n "$LV" ] && [ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] && [ -n "$COMMIT" ] && [ -n "$O" ] \
  || { echo "usage: TC= W= LV= HP= SITE= PY= COMMIT= far_point.sh D START BLOB KS0 OUT"; exit 1; }
export HP SITE PY COMMIT
T=$O/tools
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "job rc $1"; exit $1; }
mkdir -p $T $O/start/src $O/jump $O/rls $O/rls13 $O/tail
git -C $LV fetch -q origin || exit 3
for f in variant_state.py:19b05a5a70e1b6e49f700e176a4d86c265a0ea48 resample_m.py:4de5c3174ad1bad3a5a311f909db9d3ecec64b5b \
         kmax_rule.py:196f12a553edce9651fef58ef90353f3c7fb49b4 kstar_stage.sh:1c40378786bc9dceb2798e5bae1ba2f5c20e037e \
         kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157 \
         hold_timeouts.sh:b9a711cad555836b1887162281073b955c42ce21 patch_held2.py:ed6e5b84de0fc6b591771caa733a36787439af3e; do
  git -C $LV show $TC:I1098-mac-a/tools/${f%%:*} > $T/${f%%:*} || exit 3
  [ "$(git -C $LV hash-object --no-filters $T/${f%%:*})" = "${f#*:}" ] || { echo "tools/${f%%:*}: blob differs"; exit 3; }
done
[ "$(git -C $LV hash-object --no-filters $HP/ks_gate.py)" = a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7 ] || { echo "ks_gate.py is not 3b3bfc60's"; exit 5; }
SRC=
for f in I1098-mm5/ladder/D4000/rls13/release_ls_h13_D4000.0000.npz:1d2d8f3689155f83c84689b2c7f57c0f2a185be7 \
         I1098-dh610/ladder/D4628_x706/rls13/release_ls_h13_D4628.0000.npz:e65fe17733142f13d28aefffab36ad5afe85934b \
         I1098-dh610/ladder/D6666/rls13/release_ls_h13_D6666.0000.npz:47b27b55a3eb79b7c399282b82424f8866017e28 \
         I1098-mm5/ladder/D8000/rls13/release_ls_h13_D8000.0000.npz:a40d23db09012cc452651921a81b81e392ae9ee7; do
  p=${f%%:*}; q=$O/start/src/$(basename $p)
  [ -s $q ] || git -C $LV show origin/main:$p > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "source $p: blob differs"; exit 4; }
  SRC=$SRC${SRC:+,}$q
done
TSRC=
for f in I1098-mac-a/ladder_records/D4628/release_ls_h23_D4628.0000.npz:717aea659cf86342e977fd1f04ab4bedb6f77845 \
         I1098-mac-a/ladder_records/D5555/release_ls_h23_D5555.0000.npz:b2c8e15cf2f068e7457e2ff89e30831cfa488384 \
         I1098-mac-a/ladder_records/D6666/release_ls_h23_D6666.0000.npz:7d0da2d3a50ea8a1b34fef4342d4385f2d38237e \
         I1098-mac-a/ladder_records/D8000/release_ls_h23_D8000.0000.npz:39e7a5da07e48e5529364e19ba03078d74c9e60d; do
  p=${f%%:*}; q=$O/start/src/$(basename $p)
  [ -s $q ] || git -C $LV show origin/main:$p > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "tail source $p: blob differs"; exit 4; }
  TSRC=$TSRC${TSRC:+,}$q
done
S=$O/start/$(basename $SP)
[ -s $S ] || git -C $LV show origin/main:$SP > $S
[ "$(git -C $LV hash-object --no-filters $S)" = "$BLOB" ] || { echo "start state: blob differs"; exit 4; }
date -u "+start %Y-%m-%d %H:%M:%S UTC" >> $O/run.log
echo "D $D from #1088's held state $SP (blob ${BLOB:0:8}), kc 260, gate from ks0 $KS0 (bar 1e-64), held harmonics by patch_held2.py, the tail's 13-21 too, tail M 48, kmax 23, threads $TH, Python commit $COMMIT, tools raw $TC, inner_chord 0" >> $O/run.log
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || exit 1
grep -q "floor_dz=1e-12" form_s.py || exit 1
K=$O/jump/start_kc260.npz
[ -s $K ] || PYTHONPATH=$SITE:$HP $PY $T/variant_state.py $HP $S $K kc+10 >> $O/run.log 2>&1 || fin 6
if ! grep -q "^gate ks [0-9]" $O/jump/ks_gate.log 2>/dev/null; then
  nice -n 10 timeout 12h $PY -u ks_gate.py $K --bar 1e-64 --threads $TH --down 1 --step 100 --ks0 $KS0 --tries 20 \
    > $O/jump/ks_gate.log 2>&1
fi
KSG=$(grep -oE "^gate ks [0-9]+" $O/jump/ks_gate.log | awk '{print $3}')
log "ks gate (bar 1e-64): ${KSG:-none} ($(tail -2 $O/jump/ks_gate.log | head -1))"
[ -n "$KSG" ] || fin 6
J0=$O/jump/jump_ks$KSG.npz
[ -s $J0 ] || PYTHONPATH=$SITE:$HP $PY $T/variant_state.py $HP $K $J0 ks=$KSG >> $O/run.log 2>&1 || fin 6
J=$O/jump/jump_ks${KSG}_ph.npz
if [ ! -s $J ]; then
  PYTHONPATH=$SITE:$HP $PY $T/patch_held2.py $HP $J0 $J 3 $SRC > $O/jump/patch_held.log 2>&1
  log "patch_held rc $? ($(grep '^check' $O/jump/patch_held.log))"
fi
[ -s $J ] || fin 8
pilot() {  # h5's first harmonic Jacobian logged within PILOT_H hours of the release's start, else the release is ended
  local t0=$(date +%s) cap=$(( ${PILOT_H:-6} * 3600 ))
  while sleep 300; do
    grep -q "h5 outer 0: target" $O/rls/rls.log 2>/dev/null && return 0
    pgrep -f "release_ls $J $O/rls" > /dev/null || return 0
    if [ $(( $(date +%s) - t0 )) -gt $cap ]; then
      log "pilot stop: h5 outer 0's harmonic Jacobian not logged ${PILOT_H:-6} h after the release started"
      pkill -f "release_ls $J $O/rls"
      return 1
    fi
  done
}
R=$O/rls/release_ls_h11_D$DF.npz
if [ ! -s $R ]; then
  pilot &
  nice -n 10 timeout 150h $PY -u form_s.py release_ls $J $O/rls --harm 5,7,9,11 --kmax 13 --jac qd --res od --inner nk --target nk --tol 1e-36 \
    --tol_h 1e-30 --ddelta 1 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls/rls.log 2>&1
  log "rls h5-h11 rc $?"
fi
[ -s $R ] || fin 3
R13=$O/rls13/release_ls_h13_D$DF.npz
if [ ! -s $R13 ]; then
  nice -n 10 timeout 80h $PY -u form_s.py release_ls $R $O/rls13 --harm 13 --kmax 13 --jac qd --res od --inner nk --target nk --tol 1e-48 \
    --tol_h 1e-44 --ddelta 1e-25 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls13/rls.log 2>&1
  log "rls h13 rc $?"
fi
[ -s $R13 ] || fin 4
FIN=$O/tail/release_ls_h23_D$DF.npz
TS=$O/tail/h13_M48_ph.npz
if [ ! -s $FIN ] && [ ! -s $TS ] && [ -s $O/tail/release_ls.jsonl ]; then
  mv $O/tail $O/tail_v1 && mkdir -p $O/tail && log "a tail begun from the unpatched start moved to tail_v1"
fi
if [ ! -s $FIN ]; then
  [ -s $O/tail/h13_M48.npz ] || PYTHONPATH=$SITE:$HP $PY $T/resample_m.py $R13 $O/tail/h13_M48.npz 48 \
    > $O/tail/resample.log 2>&1 || fin 5
  if [ ! -s $TS ]; then
    PYTHONPATH=$SITE:$HP $PY $T/patch_held2.py $HP $O/tail/h13_M48.npz $TS 3 $TSRC --harms=13,15,17,19,21 \
      > $O/tail/patch_held.log 2>&1
    log "tail patch_held rc $? ($(grep '^check' $O/tail/patch_held.log))"
  fi
  [ -s $TS ] || fin 9
  nice -n 10 timeout 150h $PY -u form_s.py release_ls $TS $O/tail --harm 13,15,17,19,21,23 --kmax 23 \
    --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $TH \
    --outer 8 --inner_chord 0 --commit $COMMIT > $O/tail/rls.log 2>&1
  log "tail rc $?"
fi
[ -s $FIN ] || fin 7
$PY $T/kmax_rule.py $O/tail/release_ls.jsonl > $O/tail/kmax_rule.log 2>&1
log "kmax_rule rc $? ($(tail -1 $O/tail/kmax_rule.log))"
bash $T/hold_timeouts.sh $O/tail 144000 $O/tail/hold_timeouts.log &
HP=$HP SITE=$SITE PY=$PY EXTRA= INNER_CHORD=0 COMMIT=$COMMIT bash $T/kstar_stage.sh $O/tail $O/kstar $TH
r=$?
log "kstar rc $r"
echo "job rc $r $(date -u +%H:%M:%S)" >> $O/tail/run.log
fin $r
}
