#!/bin/bash
# #1098 on win2 (coordinator, 2026-12-01): D 100000's M 48 tail and k* stage after d100000_win2.sh's h13 at M 32, armed
# at once so that the run goes on with no session to start it (a token outage). At launch it fetches and blob-checks
# its tools and the tail's sources, so a bad setup fails while someone watches; then it waits for OUT/job.done (written
# when d100000_win2.sh returns) and goes on only when that driver's last "job rc" line in run.log is "job rc 0".
#   4. far_point3.sh's stage 4: resample_m.py to M 48; patch_held2.py sets harmonics 13-21 to a degree-3 fit to the
#      final M 48 states at D 4628, 5555, 6666 and 8000 (blob-checked ladder records); the tail h13..h23 by
#      Newton-Krylov (od residuals, tol 1e-48, tol_h 1e-44, ddelta 1e-25, kmax 23). Its preconditioner is one Jacobian
#      formed at the start: at M 32 that formation was the run's only memory peak (working set 56.6 GB at 8 threads,
#      commit 81.8 of 108 GB, 4.35 h; the NK steps after it held 8.6 GB). At M 48 the per-thread part grows by 1.5x
#      to 2.25x, so THREADS is 5 by default, the tail starts only at commit headroom >= 80 GB (waiting up to 48 h),
#      and a tail that exits non-zero before its first step state, without hitting a cap, is run once more at 3
#      threads. A pilot stops the tail when the preconditioner is not formed within 36 h;
#   5. kmax_rule.py v2, then kstar_stage.sh v2's k* stage inline, with its options (no Newton-Krylov, as EXTRA= in
#      far_point3.sh): kstar_stage.sh's `timeout 3h` and far_point3.sh's hold_timeouts.sh (SIGSTOP) do not work on
#      Windows, so its re-converge runs under crun with a 200 h cap.
# Each stage runs under crun, which ends the stage's process tree by its Windows pid (taskkill /T) at the cap, as in
# d100000_win2.sh. A stage whose final state exists is kept on a restart. The last act writes "tail job rc N" to
# OUT/run.log; d100000_tail.cmd then writes OUT/tail.done, which ends the second pusher. Caps: tail 400 h, gain 48 h,
# re-converge 200 h.
#     HP= SITE= PY= [THREADS=5] d100000_tail_win2.sh OUT        (OUT: d100000_win2.sh's D:/ folder; started through WMI)
{
O=$1; D=100000; DF=100000.0000; TH=${THREADS:-5}
LV=D:/choptuik-i1098-raw-live; TC2=d0fa3fece; COMMIT=16166226
[ -n "$O" ] && [ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] || { echo "usage: HP= SITE= PY= d100000_tail_win2.sh OUT"; exit 1; }
[ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 1; }
T=$O/tools
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "tail job rc $1"; exit $1; }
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
headroom() {  # commit headroom in GB (the limit less the commit charge), as mem_watch.ps1 reads it
  powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'
}
# checks at launch
git -C $LV fetch -q origin || exit 3
mkdir -p $T $O/tail $O/kstar $O/start/src
for f in resample_m.py:4de5c3174ad1bad3a5a311f909db9d3ecec64b5b patch_held2.py:ed6e5b84de0fc6b591771caa733a36787439af3e \
         kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693 kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 \
         kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157; do
  q=$T/${f%%:*}
  [ "$(git -C $LV hash-object --no-filters $q 2>/dev/null)" = "${f#*:}" ] || git -C $LV show $TC2:I1098-mac-a/tools/${f%%:*} > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "tools/${f%%:*}: blob differs"; exit 3; }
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
H0=$(headroom)
[ -n "$H0" ] || { echo "no commit headroom reading"; exit 5; }
log "tail armed: tools (raw $TC2) and the four tail sources blob-checked, headroom $H0 GB; waiting for job.done"
while [ ! -f $O/job.done ]; do sleep 600; done
grep "^job rc " $O/run.log | tail -1 | grep -q "^job rc 0 " || { log "tail: the M 32 driver's last line is not job rc 0, no tail"; exit 2; }
R13=$O/rls13/release_ls_h13_D$DF.npz
[ -s $R13 ] || fin 4
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || fin 1
FIN=$O/tail/release_ls_h23_D$DF.npz
TS=$O/tail/h13_M48_ph.npz
if [ ! -s $FIN ]; then
  [ -s $O/tail/h13_M48.npz ] || PYTHONPATH="$SITE;$HP" $PY $T/resample_m.py $R13 $O/tail/h13_M48.npz 48 \
    > $O/tail/resample.log 2>&1 || fin 5
  if [ ! -s $TS ]; then
    PYTHONPATH="$SITE;$HP" $PY $T/patch_held2.py $HP $O/tail/h13_M48.npz $TS 3 $TSRC --harms=13,15,17,19,21 \
      > $O/tail/patch_held.log 2>&1
    log "tail patch_held rc $? ($(grep '^check' $O/tail/patch_held.log | tr -d '\r'))"
  fi
  [ -s $TS ] || fin 9
  w=0
  while [ "$(headroom)" -lt 80 ] 2>/dev/null; do
    [ $w -ge 96 ] && { log "tail: commit headroom stayed under 80 GB for 48 h ($(headroom) GB)"; fin 13; }
    [ $w = 0 ] && log "tail: commit headroom $(headroom) GB, under 80 GB: waiting (up to 48 h)"
    w=$((w + 1)); sleep 1800
  done
  for th in $TH 3; do
    log "tail: start at $th threads, commit headroom $(headroom) GB (blob of h13 at M 32 $(git -C $LV hash-object --no-filters $R13 | cut -c1-8))"
    PILOT="$O/tail/rls.log|preconditioner formed|129600" crun tail 1440000 $PY -u form_s.py release_ls $TS $O/tail \
      --harm 13,15,17,19,21,23 --kmax 23 --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk \
      --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $th --outer 8 --inner_chord 0 --commit $COMMIT \
      >> $O/tail/rls.log 2>&1
    log "tail rc $RC at $th threads"
    [ -s $FIN ] || [ $RC = 0 ] || [ $CAPPED = 1 ] || [ -s $O/tail/release_ls_h13_D${DF}_step.npz ] || [ $th = 3 ] && break
    log "tail: exit $RC before its first step state, no cap: once more at 3 threads"
  done
fi
[ -s $FIN ] || fin 7
$PY $T/kmax_rule.py $O/tail/release_ls.jsonl > $O/tail/kmax_rule.log 2>&1
log "kmax_rule rc $? ($(tail -1 $O/tail/kmax_rule.log | tr -d '\r'))"
# the k* stage: kstar_stage.sh v2 (raw blob 1c403787), inline
K=15; KM=23
RK=$O/tail/release_ls_h${K}_D$DF.npz
[ -s $RK ] || fin 10
if ! grep -q "^gain_qd " $O/kstar/gain.log 2>/dev/null; then
  PYTHONPATH="$SITE;$HP" crun kgain 172800 $PY -u $T/kstar_gain.py $FIN --kfreeze $K --threads $TH > $O/kstar/gain.log 2>&1
fi
G=$(grep -oE "^gain_qd [0-9.e+-]+" $O/kstar/gain.log | awk '{print $2}')
[ -n "$G" ] || fin 11
PYTHONPATH="$SITE;$HP" $PY $T/kstar_summary.py $O/tail/release_ls.jsonl $K $G $O/kstar/kstar.json >> $O/kstar/run.log 2>&1 || fin 12
if $PY -c "import json, sys; sys.exit(0 if json.load(open('$O/kstar/kstar.json'))['bound_before'] > 1e-27 else 1)"; then
  if [ ! -s $O/kstar/release_ls_h${K}_D$DF.npz ]; then
    crun kreconv 720000 $PY -u form_s.py release_ls $RK $O/kstar --harm $K --kmax $KM --jac qq --res od --tol 1e-62 \
      --tol_h 1e-50 --ddelta 1e-40 --threads $TH --outer 4 --inner_chord 0 --commit $COMMIT > $O/kstar/rls.log 2>&1
    log "kstar reconv rc $RC"
  fi
  $PY - $O/tail/release_ls.jsonl $O/kstar/release_ls.jsonl $K >> $O/kstar/run.log 2>&1 <<'PYEOF' || fin 6
import json, sys
rec = lambda p: [json.loads(x) for x in open(p) if x.strip()]
fb = [r for r in rec(sys.argv[1]) if r.get("harm") == int(sys.argv[3]) and r.get("done")][-1]["F"]
f0 = rec(sys.argv[2])[0]["F"]
ok = f0 <= 100 * fb
print(f"k* system check: the re-converge starts at |F| {f0:.3e}, the tail released h{sys.argv[3]} at {fb:.3e}: "
      + ("the same system" if ok else "a different system (exit 6; kstar.json keeps the bound before)"))
sys.exit(0 if ok else 1)
PYEOF
  PYTHONPATH="$SITE;$HP" $PY $T/kstar_summary.py $O/tail/release_ls.jsonl $K $G $O/kstar/kstar.json \
    $O/kstar/release_ls.jsonl $RK >> $O/kstar/run.log 2>&1 || fin 5
else
  log "k* bound within 1e-27: no re-converge"
fi
fin 0
}
