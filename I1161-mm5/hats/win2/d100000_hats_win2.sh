#!/bin/bash
# #1161 on win2 (D 100000): starts the tail's h15 and h17 from posted hats instead of the start patch's values. Written
# beside d100000_tail_win2.sh (raw blob 9305a3a8, I1098-win2/ladder/D100000), whose tail is running: this script does not
# edit it, it waits for that tail's h13 stage to end, then replaces the tail, as follows.
#   1. Launch checks, while someone watches: the tools and the CSV by blob, the real pipeline (patch_hats.py and its
#      independent check) on the tail's own start state with the real far rows, and a dry walk of the tail's process
#      chain. HATS_DRY=1 stops here.
#   2. Wait for "h13 nk totals" in tail/rls.log. release_ls prints it after it has saved the stage's state and its
#      preconditioner, and before h15's first outer step, which takes about 18 h of target solve and writes nothing.
#   3. Take over: the h13 state, its preconditioner and the jsonl are checked (CRC, h13's last record done, no record of
#      any other harmonic, no h15 step state). The hats state (patch_hats.py, then patch_hats_check.py) is made while the
#      plain tail still runs. Only then is the tail ended: kill_tail.ps1 ends d100000_tail.cmd first, without its tree, so
#      that it cannot write tail.done, then the tree of the tail's bash. Any failure before that line leaves the plain
#      tail running and exits 0; nothing has been lost.
#   4. hats_reconverge.py solves the held system at the hats (the patch moves p1's samples only, so the patched state's
#      target residual is 1e-18 until the other unknowns follow), then hats_resid.py gates the result (target |F| at most
#      1e-48). A failure of either, or a cap, goes back to the plain restart from the unpatched h13 state, logged as such.
#   5. release_ls --harm 15,17,19,21,23 from that state in the tail's own folder (so tail/release_ls.jsonl is one log of
#      the whole tail), with the tail's options. Then the tail's end, copied from d100000_tail_win2.sh and checked equal by
#      test_hats_mock.sh: kmax_rule.py, and the k* stage. The last act writes "tail job rc N" to run.log.
# d100000_hats.cmd writes tail.done only when this script wrote OUT/hats.took_over, which it does just before the kill.
#     HP= SITE= PY= [THREADS=5] [HATS_K=15,17] [HATS_DRY=1] d100000_hats_win2.sh OUT
# Test hooks (the Mac mock sets them): HATS_LIB=1 (source without running main), HATS_TC2, HATS_COMMIT, POLL, RETRY_S, RC_CAP,
# CRUN_POLL, HEAD_POLL, FORMS, RECONV, RESID. Operator hooks: HATS_RESUME=STATE [HATS_RESUME_HARM=17,19,21,23] [HATS_RESUME_PC=FILE], see HATS_PROCEDURE.md.
O=; D=100000; DF=100000.0000
LV=${LV:-D:/choptuik-i1098-raw-live}; TC2=${HATS_TC2:-d0fa3fece}; COMMIT=${HATS_COMMIT:-16166226}
TH=${THREADS:-5}; HK=${HATS_K:-15,17}; POLL=${POLL:-20}; RC_CAP=${RC_CAP:-216000}
# raw blobs, I1161-mm5/hats at origin/main
P_PATCH=070e54453b37bff9abbf0126caa57604f9ef6768; P_CHECK=405e522d7dcdc231c3291f89b199b2ffb2d96193; P_RESID=53ff1a158108969365946cd7f539a8be39e69f2d; P_RECONV=886c8f242af9763de7ed6e04f815ec0b6c18d10f; P_KILL=a328a611ef13ff37d9ee5d992bb0a824bd892557
P_CSV=1795b1ddb904b25427d43d73264c41fd39005846

log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
hlog() { echo "hats: $*" | sed "s/\$/ $(date -u '+%Y-%m-%d %H:%M:%S')/" | tee -a $HT/hats.log >> $O/run.log; }
fin() { log "tail job rc $1"; exit $1; }
winpid() { if [ -r /proc/$1/winpid ]; then cat /proc/$1/winpid; else echo $1; fi; }
crun() {  # NAME CAP_S CMD...: CMD in the background; its tree ended at CAP_S, or by PILOT="file|pattern|seconds"
  local name=$1 cap=$2; shift 2
  local t0=$(date +%s) pid wpid pf= pp= ps=
  [ -n "$PILOT" ] && IFS='|' read -r pf pp ps <<< "$PILOT"
  "$@" &
  pid=$!
  wpid=$(winpid $pid)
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
    sleep ${CRUN_POLL:-30}
  done
  wait $pid; RC=$?
  log "$name: exit $RC, wall $(( $(date +%s) - t0 )) s, stopped $CAPPED"
}
headroom() {  # commit headroom in GB (the limit less the commit charge), as mem_watch.ps1 reads it
  powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'
}
ps_walk() {  # the tail's process chain, nothing ended: 0 found, 2 no tail running
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$T/kill_tail.ps1" -RunLog "$O/run.log" | tr -d '\r'
  return ${PIPESTATUS[0]}
}
ps_kill() {  # ends d100000_tail.cmd (not its tree), then the tail's bash tree: 0 all gone
  powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$T/kill_tail.ps1" -RunLog "$O/run.log" -Kill | tr -d '\r'
  return ${PIPESTATUS[0]}
}
pin() {  # PATH BLOB SPEC: PATH holds the blob, fetched with git show SPEC from the raw clone when it does not
  [ "$(git -C $LV hash-object --no-filters $1 2>/dev/null)" = "$2" ] || git -C $LV show "$3" > $1
  [ "$(git -C $LV hash-object --no-filters $1)" = "$2" ] || { echo "$1: blob differs from $2"; return 1; }
}
fix_nl() {  # a line cut by the kill must not run into the next record
  [ -s $1 ] && [ "$(tail -c1 $1 | od -An -c | tr -d ' ')" != '\n' ] && echo >> $1
  return 0
}
h13_ready() {  # 0 ready; 2 h13 did not release; 3 too late (another harmonic has a record or a step state); 1 retry
  $PY -I - $TL $DF <<'PYEOF'
import json, os, sys, zipfile
tl, df = sys.argv[1], sys.argv[2]
st = f"{tl}/release_ls_h13_D{df}.npz"
try:
    for p in (st, st[:-4] + "_pc.npz"):
        with zipfile.ZipFile(p) as z:
            bad = z.testzip()
            if bad:
                print(f"{p}: member {bad} fails its CRC")
                sys.exit(1)
    rec = [json.loads(x) for x in open(f"{tl}/release_ls.jsonl") if x.strip()]
except (OSError, ValueError, zipfile.BadZipFile) as e:
    print(f"not readable yet: {e}")
    sys.exit(1)
h13 = [r for r in rec if r.get("harm") == 13]
if any(r.get("harm") != 13 for r in rec) or os.path.exists(f"{tl}/release_ls_h15_D{df}_step.npz"):
    print("another harmonic has a record or a step state")
    sys.exit(3)
if not h13 or h13[-1].get("done") is not True:
    print(f"h13 ended not released: last record {h13[-1] if h13 else None}")
    sys.exit(2)
print(f"h13 released at outer {h13[-1].get('outer')}, Delta {h13[-1].get('Delta')}")
PYEOF
}
checks() {  # launch checks; exit codes as d100000_tail_win2.sh's
  git -C $LV fetch -q origin || exit 3
  mkdir -p $T $HT
  for f in kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693 kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 \
           kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157; do
    pin $T/${f%%:*} ${f#*:} $TC2:I1098-mac-a/tools/${f%%:*} || exit 3
  done
  for f in patch_hats.py:$P_PATCH patch_hats_check.py:$P_CHECK hats_resid.py:$P_RESID hats_reconverge.py:$P_RECONV; do
    pin $T/${f%%:*} ${f#*:} origin/main:I1161-mm5/hats/tools/${f%%:*} || exit 3
  done
  pin $T/kill_tail.ps1 $P_KILL origin/main:I1161-mm5/hats/win2/kill_tail.ps1 || exit 3
  pin $HT/refit_d100000.csv $P_CSV origin/main:I1161-mm5/refit_d100000.csv || exit 3
  [ "${HK%%,*}" = 15 ] || { echo "HATS_K must start at 15 (the held system is re-solved at its first harmonic)"; exit 3; }
  case "$HK" in 15|15,17) ;; *) echo "HATS_K is 15 or 15,17 (a hat of 19 or above is not posted for use)"; exit 3;; esac
  [ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 3; }
  # the real pipeline on the tail's own start state: its h15 and h17 are the patch the refit measured the hats against
  local S=$TL/h13_M48_ph.npz
  [ -s $S ] || { echo "no $S"; exit 4; }
  PYTHONPATH=$SITE $PY $T/patch_hats.py $HP $S $HT/launch_test.npz $HT/refit_d100000.csv --k=$HK --kind=far \
    > $HT/launch_patch.log 2>&1 || { echo "launch: patch_hats on the start state fails (launch_patch.log)"; exit 4; }
  $PY -I $T/patch_hats_check.py $S $HT/launch_test.npz $HT/refit_d100000.csv --k=$HK --kind=far \
    > $HT/launch_check.log 2>&1 || { echo "launch: the check of that patch fails (launch_check.log)"; exit 4; }
  hlog "launch: tools and CSV blob-checked; the start state (blob $(git -C $LV hash-object --no-filters $S | cut -c1-8)) takes the hats $HK ($(grep '^check' $HT/launch_patch.log | tr -d '\r' | cut -c1-120))"
  ps_walk > $HT/launch_walk.log 2>&1 || { echo "launch: no tail chain found (launch_walk.log)"; cat $HT/launch_walk.log; exit 5; }
  hlog "launch: the tail's chain found, nothing ended: $(grep '^python' $HT/launch_walk.log)"
}
watch_h13() {
  local n=0
  while ! grep -q "h13 nk totals" $TL/rls.log 2>/dev/null; do
    if grep -q "^tail job rc " $O/run.log 2>/dev/null; then hlog "the tail finished before a h13 end was seen: no hats"; exit 0; fi
    [ $((n % (3600 / POLL))) = 0 ] && hlog "waiting for h13's end: $(grep -a 'h13 outer' $TL/rls.log | tail -1 | tr -d '\r' | cut -c1-110)"
    n=$((n + 1)); sleep $POLL
  done
  hlog "h13's end seen in tail/rls.log"
}
plain_tail() {  # START: release_ls from START, then the tail's end
  START=$1
  fix_nl $TL/nk.jsonl; fix_nl $TL/release_ls.jsonl
  PC=${HATS_RESUME_PC:-${START%.npz}_pc.npz}
  [ -s $PC ] || { hlog "no preconditioner $PC for $START"; fin 8; }
  for th in $TH 3; do
    log "tail: start at $th threads from $(basename $START), commit headroom $(headroom) GB"
    PILOT="$HT/rls_restart.log|starts|7200" crun tail 1440000 $PY -u ${FORMS:-form_s.py} release_ls $START $TL \
      --harm ${HATS_RESUME_HARM:-15,17,19,21,23} --kmax 23 --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk \
      --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $th --outer 8 --inner_chord 0 --commit $COMMIT \
      --nk_pc $PC >> $HT/rls_restart.log 2>&1
    log "tail rc $RC at $th threads"
    [ -s $FIN ] || [ $RC = 0 ] || [ $CAPPED = 1 ] || [ -s $TL/release_ls_h15_D${DF}.npz ] || [ -s $TL/release_ls_h15_D${DF}_step.npz ] \
      || [ $th = 3 ] && break
    log "tail: exit $RC before h15's first state, no cap: once more at 3 threads"
  done
  tail_end
}
wait_headroom() {  # 0 at >= 80 GB, 1 after 48 h
  local w=0
  while [ "$(headroom)" -lt 80 ] 2>/dev/null; do
    [ $w -ge 96 ] && { hlog "commit headroom stayed under 80 GB for 48 h ($(headroom) GB)"; return 1; }
    [ $w = 0 ] && hlog "commit headroom $(headroom) GB, under 80 GB: waiting (up to 48 h)"
    w=$((w + 1)); sleep ${HEAD_POLL:-1800}
  done
  return 0
}
takeover() {
  local r n=0
  while :; do
    h13_ready > $HT/h13_ready.log 2>&1; r=$?
    [ $r != 1 ] && break
    n=$((n + 1)); [ $n -ge 12 ] && break
    sleep ${RETRY_S:-10}
  done
  hlog "h13 state check rc $r: $(tr -d '\r' < $HT/h13_ready.log | tail -1 | cut -c1-160)"
  [ $r = 0 ] || { hlog "no takeover (rc $r: 1 unreadable, 2 h13 not released, 3 too late): the plain tail goes on"; exit 0; }
  H13=$TL/release_ls_h13_D$DF.npz; HS=$HT/h13_hat.npz; HR=$HT/h13_hat_rc.npz
  PYTHONPATH=$SITE $PY $T/patch_hats.py $HP $H13 $HS $HT/refit_d100000.csv --k=$HK --kind=far > $HT/patch_hats.log 2>&1; local r1=$?
  $PY -I $T/patch_hats_check.py $H13 $HS $HT/refit_d100000.csv --k=$HK --kind=far > $HT/patch_hats_check.log 2>&1; local r2=$?
  hlog "patch_hats rc $r1, check rc $r2 ($(grep '^check' $HT/patch_hats.log | tr -d '\r' | cut -c1-110))"
  { [ $r1 = 0 ] && [ $r2 = 0 ] && [ -s $HS ]; } || { hlog "the hats state fails: the plain tail goes on, nothing ended"; exit 0; }
  : > $O/hats.took_over
  hlog "ending the plain tail: its h15 outer 0 target solve is discarded"
  ps_kill >> $HT/kill.log 2>&1; local rk=$?
  hlog "kill_tail rc $rk"
  if [ $rk = 4 ] || ps_walk > /dev/null 2>&1; then  # a survivor reported by the kill (rc 4) may be a child, which ps_walk cannot see
    mv $O/hats.took_over $O/hats.took_over.not_ended
    hlog "the tail still runs after the kill (rc $rk, kill.log): hats not applied, the plain tail goes on"
    exit 6
  fi
  [ -e $O/tail.done ] && mv $O/tail.done $O/tail.done.moved_by_hats
  START=$H13; MODE=plain
  if wait_headroom; then
    hlog "re-converge at the hats (hats_reconverge.py, cap $RC_CAP s)"
    crun hrc $RC_CAP $PY -u ${RECONV:-$T/hats_reconverge.py} $HP $HS $HR 15 --kmax=23 --threads=$TH --nk_pc=${H13%.npz}_pc.npz \
      --nk_log=$HT/reconverge_nk.jsonl > $HT/reconverge.log 2>&1
    local rr=$RC
    $PY -u ${RESID:-$T/hats_resid.py} $HP $HR 15 --kmax=23 --threads=$TH > $HT/resid_rc.log 2>&1
    local g; g=$(awk '/^target \|F\|/ {print $3}' $HT/resid_rc.log | tr -d '\r')
    if [ $rr = 0 ] && [ -s $HR ] && [ -s ${HR%.npz}_pc.npz ] && [ -n "$g" ] \
       && $PY -I -c "import sys; sys.exit(0 if float('$g') <= 1e-48 else 1)"; then
      START=$HR; MODE=hats
      hlog "re-converged, target |F| $g (gate 1e-48): the tail goes on from the hats"
    else
      hlog "FALLBACK: re-converge rc $rr, target |F| '$g' (gate 1e-48): the plain restart from the unpatched h13 state"
    fi
  else
    hlog "FALLBACK: no headroom for the re-converge: the plain restart from the unpatched h13 state"
  fi
  plain_tail $START
}
main() {
  O=$1
  [ -n "$O" ] && [ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] || { echo "usage: HP= SITE= PY= d100000_hats_win2.sh OUT"; exit 1; }
  T=$O/tools; HT=$O/hats; TL=$O/tail; FIN=$TL/release_ls_h23_D$DF.npz
  mkdir -p $HT $O/kstar
  export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
  cd $HP || exit 1
  [ -s $FIN ] && { hlog "the tail has finished: no hats"; exit 0; }
  if [ -n "$HATS_RESUME" ]; then  # by hand, after a stop: the plain tail from that state, no wait, no kill
    hlog "resume: release_ls --harm ${HATS_RESUME_HARM:-15,17,19,21,23} from $HATS_RESUME"
    plain_tail "$HATS_RESUME"
  fi
  checks
  [ -n "$HATS_DRY" ] && { hlog "dry run ends: nothing waits, nothing ended"; exit 0; }
  hlog "armed: hats $HK, the tail ends at h13's end"
  watch_h13
  takeover
}
# BEGIN tail-end (lines of d100000_tail_win2.sh from its fin 7 test to fin 0, blob 9305a3a8)
tail_end() {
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
# END tail-end
[ -n "$HATS_LIB" ] && return 0
main "$@"
exit $?
