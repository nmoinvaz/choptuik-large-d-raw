#!/bin/bash
# #1098 far points on dh610 (coordinator, 2026-11-28): D 50000 by the ladder's stages (ladder_point2.sh's options),
# started from #1088's held solve at D 50000 (I1088-mm5/L50000/lastnode_D50000.0000_step.npz, blob e5ae2c2c: x_l
# 0.706965340034678, its own L = 20 node; a 124.995 = n/400; 6513 Taylor steps; harmonics 5-13 held; qd |F| 1.67e-27)
# in place of the ladder's jump, which would re-solve the same held system at ks 1.5 n + 20 = 75017:
#   0. the state at kc 260 (variant_state.py kc+10; #1088's kc + 20 tail check moved F by 0);
#   1. ks_gate.py's downward gate from ks0 51000, step 100, bar 1e-64 (the gated ks was n + 602 to n + 636 at D 4628,
#      5555, 6666 and 8000), then the state at the gated ks (variant_state.py ks=);
#   2. release_ls h5..h11 (tol 1e-36) and h13 (tol 1e-48, ddelta 1e-25) at M 32;
#   3. resample_m.py to M 48 and the tail h13..h23 (qq, od, tol 1e-48, ddelta 1e-25);
#   4. kmax_rule.py, then kstar_stage.sh under hold_timeouts.sh (CAP 40 h on its 3 h re-converge limit).
# Fastmul7 (hp_z, site_z, Python c21ba40d), THREADS threads (18 by default), nice 10. A stage whose final state exists is
# kept on a restart. Stop rules: a pilot watchdog ends the release when h5's first harmonic Jacobian is not logged 6 h
# after it starts (predicted 1.5-2.5 h); timeouts of 12 h (gate), 150 h (h5-h11), 80 h (h13) and 150 h (tail);
# release_ls's own floor rules. The last act writes "job rc N" to run.log.
#
#     TC=<raw commit> [THREADS=18] d50000_610.sh      (detached: systemd-run --user)
{
W=/home/nathan/Source/choptuik-large-d-1088a
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
L=$LV/I1098-dh610/ladder
T=$L/tools5
O=$L/D50000
TH=${THREADS:-18}
DF=50000.0000
export HP=$W/hp_z SITE=$W/site_z PY=$(cat $W/python_path) COMMIT=c21ba40d
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "job rc $1"; exit $1; }
[ -n "$TC" ] || { echo "TC (the raw commit of the tools) is not set"; exit 1; }
mkdir -p $T $O/start $O/jump $O/rls $O/rls13 $O/tail
git -C $LV fetch -q origin || exit 3
for f in variant_state.py:19b05a5a70e1b6e49f700e176a4d86c265a0ea48 resample_m.py:4de5c3174ad1bad3a5a311f909db9d3ecec64b5b \
         kmax_rule.py:196f12a553edce9651fef58ef90353f3c7fb49b4 kstar_stage.sh:6d29dfc0225a2eff0be932cb849e656c190a0b6e \
         kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157 \
         hold_timeouts.sh:b9a711cad555836b1887162281073b955c42ce21; do
  git -C $LV show $TC:I1098-mac-a/tools/${f%%:*} > $T/${f%%:*} || exit 3
  [ "$(git -C $LV hash-object --no-filters $T/${f%%:*})" = "${f#*:}" ] || { echo "tools5/${f%%:*}: blob differs"; exit 3; }
done
[ "$(git -C $LV hash-object --no-filters $HP/ks_gate.py)" = a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7 ] || { echo "ks_gate.py is not 3b3bfc60's"; exit 5; }
S=$O/start/lastnode_D50000.0000_step.npz
[ -s $S ] || git -C $LV show origin/main:I1088-mm5/L50000/lastnode_D50000.0000_step.npz > $S
[ "$(git -C $LV hash-object --no-filters $S)" = e5ae2c2cb7472613fe79c6dfb1d6bcde25b703ef ] || { echo "start state: blob differs"; exit 4; }
date -u "+start %Y-%m-%d %H:%M:%S UTC" >> $O/run.log
echo "D 50000 from #1088's held state (blob e5ae2c2c), kc 260, gate from ks0 51000 (bar 1e-64), tail M 48, kmax 23, threads $TH, Python commit $COMMIT, tools raw $TC, inner_chord 0" >> $O/run.log
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || exit 1
grep -q "floor_dz=1e-12" form_s.py || exit 1
K=$O/jump/start_kc260.npz
[ -s $K ] || PYTHONPATH=$SITE:$HP $PY $T/variant_state.py $HP $S $K kc+10 >> $O/run.log 2>&1 || fin 6
if ! grep -q "^gate ks [0-9]" $O/jump/ks_gate.log 2>/dev/null; then
  nice -n 10 timeout 12h $PY -u ks_gate.py $K --bar 1e-64 --threads $TH --down 1 --step 100 --ks0 51000 --tries 20 \
    > $O/jump/ks_gate.log 2>&1
fi
KSG=$(grep -oE "^gate ks [0-9]+" $O/jump/ks_gate.log | awk '{print $3}')
log "ks gate (bar 1e-64): ${KSG:-none} ($(tail -2 $O/jump/ks_gate.log | head -1))"
[ -n "$KSG" ] || fin 6
J=$O/jump/jump_ks$KSG.npz
[ -s $J ] || PYTHONPATH=$SITE:$HP $PY $T/variant_state.py $HP $K $J ks=$KSG >> $O/run.log 2>&1 || fin 6
pilot() {  # h5's first harmonic Jacobian logged within 6 h of the release's start, else the release is ended
  local t0=$(date +%s)
  while sleep 300; do
    grep -q "h5 outer 0: target" $O/rls/rls.log 2>/dev/null && return 0
    pgrep -f "release_ls $J $O/rls" > /dev/null || return 0
    if [ $(( $(date +%s) - t0 )) -gt 21600 ]; then
      log "pilot stop: h5 outer 0's harmonic Jacobian not logged 6 h after the release started"
      pkill -f "release_ls $J $O/rls"
      return 1
    fi
  done
}
R=$O/rls/release_ls_h11_D$DF.npz
if [ ! -s $R ]; then
  pilot &
  nice -n 10 timeout 150h $PY -u form_s.py release_ls $J $O/rls --harm 5,7,9,11 --kmax 13 --jac qd --res od --tol 1e-36 \
    --tol_h 1e-30 --ddelta 1 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls/rls.log 2>&1
  log "rls h5-h11 rc $?"
fi
[ -s $R ] || fin 3
R13=$O/rls13/release_ls_h13_D$DF.npz
if [ ! -s $R13 ]; then
  nice -n 10 timeout 80h $PY -u form_s.py release_ls $R $O/rls13 --harm 13 --kmax 13 --jac qd --res od --tol 1e-48 \
    --tol_h 1e-44 --ddelta 1e-25 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls13/rls.log 2>&1
  log "rls h13 rc $?"
fi
[ -s $R13 ] || fin 4
FIN=$O/tail/release_ls_h23_D$DF.npz
if [ ! -s $FIN ]; then
  [ -s $O/tail/h13_M48.npz ] || PYTHONPATH=$SITE:$HP $PY $T/resample_m.py $R13 $O/tail/h13_M48.npz 48 \
    > $O/tail/resample.log 2>&1 || fin 5
  nice -n 10 timeout 150h $PY -u form_s.py release_ls $O/tail/h13_M48.npz $O/tail --harm 13,15,17,19,21,23 --kmax 23 \
    --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $TH \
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
