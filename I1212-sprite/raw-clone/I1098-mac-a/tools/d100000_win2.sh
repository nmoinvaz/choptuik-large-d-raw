#!/bin/bash
# #1098 on win2 (coordinator, 2026-11-29): the far point D 100000 under Git Bash on Windows, through h13's release at
# M 32. The M 48 tail and the k* stage follow in a second script once h13 is released.
#   0. the guess (form_s_lastnode.py, as d32000_610.sh): degree 2 in 1/n from #1088's held states at D 10000, 20000
#      and 50000 (I1088-mm5/L50000, blob-checked), carried to D 100000's L = 20 node x_l 0.707036065559101,
#      a = n/400 = 249.995, ks 101000, kc 250. Stop rule: its largest block max |F| (meta guess_blocks) at most 1e-9;
#   1. far_point2.sh's stages 0-3: kc+10 (variant_state.py), ks_gate.py downward from ks0 101000 (step 100, bar 1e-64),
#      the state at the gated ks, patch_held2.py for harmonics 5-13 (far_point2.sh's sources and blobs), then
#      release_ls h5..h11 and h13 at M 32 with far_point2.sh's options plus --inner nk --target nk (#1117).
# Changes for Windows, which has no systemd, pgrep, pkill or SIGSTOP: each Python stage runs under crun, which ends its
# process tree by exact pid (taskkill /T) at the stage's cap, in place of timeout; the pilot watchdog is part of crun;
# no nice (a lone thread at BelowNormal ran slowly on win2). Every path handed to Python is a D:/ or C:/ path, since
# MSYS converts no path inside a comma-separated list. A stage whose final state exists is kept on a restart.
# Caps: guess 24 h, gate 48 h (each try is an octo-double residual pair at ks near 100800), h5-h11 300 h, h13 160 h.
#     HP= SITE= PY= [THREADS=8] [PILOT_H=12] d100000_win2.sh OUT        (OUT: a D:/ path in LV; started through WMI)
{
O=$1; D=100000; DF=100000.0000; KS0=101000; TH=${THREADS:-8}
LV=D:/choptuik-i1098-raw-live; TC=59da1c568; COMMIT=16166226
[ -n "$O" ] && [ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] || { echo "usage: HP= SITE= PY= d100000_win2.sh OUT"; exit 1; }
[ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 1; }
T=$O/tools; G=$O/guess
mkdir -p $T $G/inputs $O/start/src $O/jump $O/rls $O/rls13
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "job rc $1"; exit $1; }
crun() {  # NAME CAP_S CMD...: CMD in the background; its tree ended at CAP_S, or by PILOT="file|pattern|seconds"
  local name=$1 cap=$2; shift 2
  local t0=$(date +%s) pid wpid pf= pp= ps=
  [ -n "$PILOT" ] && IFS='|' read -r pf pp ps <<< "$PILOT"
  "$@" &
  pid=$!
  wpid=$(cat /proc/$pid/winpid)
  log "$name: root pid $wpid, cap $cap s${pf:+, pilot '$pp' in $(basename $pf) within $ps s}"
  CAPPED=0
  while kill -0 $pid 2>/dev/null; do
    local el=$(( $(date +%s) - t0 ))
    if [ $el -ge $cap ] || { [ -n "$pf" ] && [ $el -ge $ps ] && ! grep -q "$pp" $pf 2>/dev/null; }; then
      log "$name: stopped at $el s ($([ $el -ge $cap ] && echo cap || echo pilot)), the tree of pid $wpid ended"
      MSYS2_ARG_CONV_EXCL='*' taskkill /T /F /PID $wpid > /dev/null 2>&1
      CAPPED=1
      break
    fi
    sleep 30
  done
  wait $pid; RC=$?
  log "$name: exit $RC, wall $(( $(date +%s) - t0 )) s, stopped $CAPPED"
}
git -C $LV fetch -q origin || exit 3
for f in variant_state.py:19b05a5a70e1b6e49f700e176a4d86c265a0ea48 resample_m.py:4de5c3174ad1bad3a5a311f909db9d3ecec64b5b \
         kmax_rule.py:196f12a553edce9651fef58ef90353f3c7fb49b4 kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 \
         kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157 patch_held2.py:ed6e5b84de0fc6b591771caa733a36787439af3e; do
  [ -s $T/${f%%:*} ] || git -C $LV show $TC:I1098-mac-a/tools/${f%%:*} > $T/${f%%:*} || exit 3
  [ "$(git -C $LV hash-object --no-filters $T/${f%%:*})" = "${f#*:}" ] || { echo "tools/${f%%:*}: blob differs"; exit 3; }
done
[ "$(git -C $LV hash-object --no-filters $HP/ks_gate.py)" = a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7 ] || { echo "ks_gate.py is not 3b3bfc60's"; exit 5; }
GSRC=
for f in I1088-mm5/L50000/inputs/D10000_converged_step.npz:f4cd82c0e85b9873f16be13739fc0c3b0742c8d7 \
         I1088-mm5/L50000/inputs/lastnode_D20000.0000.npz:0ec5aba927a9475f7d13e96e9c736a923f5c9051 \
         I1088-mm5/L50000/lastnode_D50000.0000_step.npz:e5ae2c2cb7472613fe79c6dfb1d6bcde25b703ef; do
  p=${f%%:*}; q=$G/inputs/$(basename $p)
  [ -s $q ] || git -C $LV show origin/main:$p > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "guess input $p: blob differs"; exit 4; }
  GSRC=$GSRC${GSRC:+,}$q
done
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
date -u "+start %Y-%m-%d %H:%M:%S UTC" >> $O/run.log
log "D $D: guess from #1088's D 10000/20000/50000 held states, kc 260, gate from ks0 $KS0 (bar 1e-64), held harmonics by patch_held2.py, Newton-Krylov releases, threads $TH, HP $HP ($COMMIT), SITE $SITE, tools raw $TC"
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || exit 1
grep -q "floor_dz=1e-12" form_s.py || exit 1
GS=$G/guess_D$DF.npz
if [ ! -s $GS ]; then
  PYTHONPATH="$SITE;$HP" crun guess 86400 $PY -u form_s_lastnode.py guess $G --D $D --states_s "$GSRC" \
    --xl 0.707036065559101 --mob 249.995 --ks $KS0 --kc 250 --deg 2 --threads $TH > $G/guess.log 2>&1
fi
[ -s $GS ] || fin 3
H=$(PYTHONPATH="$SITE;$HP" $PY -c "from octo_corrector import load_o; z, m = load_o('$GS'); print(max(m['guess_blocks']))" | tr -d '\r')
log "guess's largest block max |F| (meta guess_blocks): ${H:-not found} (bar 1e-9)"
$PY -c "import sys; sys.exit(0 if float('${H:-1}') <= 1e-9 else 1)" || fin 5
K=$O/jump/start_kc260.npz
[ -s $K ] || PYTHONPATH="$SITE;$HP" $PY $T/variant_state.py $HP $GS $K kc+10 >> $O/run.log 2>&1 || fin 6
if ! grep -q "^gate ks [0-9]" $O/jump/ks_gate.log 2>/dev/null; then
  crun gate 172800 $PY -u ks_gate.py $K --bar 1e-64 --threads $TH --down 1 --step 100 --ks0 $KS0 --tries 20 \
    > $O/jump/ks_gate.log 2>&1
fi
KSG=$(grep -oE "^gate ks [0-9]+" $O/jump/ks_gate.log | awk '{print $3}')
log "ks gate (bar 1e-64): ${KSG:-none} ($(tail -2 $O/jump/ks_gate.log | head -1 | tr -d '\r'))"
[ -n "$KSG" ] || fin 6
J0=$O/jump/jump_ks$KSG.npz
[ -s $J0 ] || PYTHONPATH="$SITE;$HP" $PY $T/variant_state.py $HP $K $J0 ks=$KSG >> $O/run.log 2>&1 || fin 6
J=$O/jump/jump_ks${KSG}_ph.npz
if [ ! -s $J ]; then
  PYTHONPATH="$SITE;$HP" $PY $T/patch_held2.py $HP $J0 $J 3 $SRC > $O/jump/patch_held.log 2>&1
  log "patch_held rc $? ($(grep '^check' $O/jump/patch_held.log | tr -d '\r'))"
fi
[ -s $J ] || fin 8
R=$O/rls/release_ls_h11_D$DF.npz
if [ ! -s $R ]; then
  PILOT="$O/rls/rls.log|h5 outer 0: target|$(( ${PILOT_H:-12} * 3600 ))" crun rls 1080000 $PY -u form_s.py release_ls $J $O/rls \
    --harm 5,7,9,11 --kmax 13 --jac qd --res od --inner nk --target nk --tol 1e-36 --tol_h 1e-30 --ddelta 1 \
    --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls/rls.log 2>&1
  log "rls h5-h11 rc $RC"
fi
[ -s $R ] || fin 3
R13=$O/rls13/release_ls_h13_D$DF.npz
if [ ! -s $R13 ]; then
  crun rls13 576000 $PY -u form_s.py release_ls $R $O/rls13 --harm 13 --kmax 13 --jac qd --res od --inner nk --target nk \
    --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls13/rls.log 2>&1
  log "rls h13 rc $RC"
fi
[ -s $R13 ] || fin 4
fin 0
}
