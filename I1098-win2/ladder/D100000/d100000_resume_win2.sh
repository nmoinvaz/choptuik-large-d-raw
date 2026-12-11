#!/bin/bash
# #1098 on win2 (coordinator, 2026-12-11): resume D 100000's M 48 tail after the reboot of 2026-12-09 04:33 UTC killed
# d100000_tail_win2.sh during h13's third outer step. The tail starts again from the last saved step state, h13 after
# outer 1 (|F| 5.26e-51, saved 2026-12-08 12:48 UTC), with its preconditioner beside it, and the same options, kernel
# and commit as the first tail. release_ls reads the held values from the state, so --harm 13,... resumes; its outer
# count starts again at 0. The resumed tail writes into tail_r; kmax_rule.py and the k* stage read the first tail's
# release_ls.jsonl followed by tail_r's (k_release_ls.jsonl). Stages as in d100000_tail_win2.sh, with its caps (tail
# 400 h, gain 48 h, re-converge 200 h), its headroom wait (80 GB) and a pilot: no Newton-Krylov solve line in
# tail_r/rls.log within 60 h ends the tail. tail_r must be new: a second restart is the coordinator's to plan
# (exit 14). The last act writes "resume job rc N" to OUT/run.log; d100000_resume.cmd then writes OUT/resume.done.
#     HP= SITE= PY= [THREADS=5] d100000_resume_win2.sh OUT        (OUT: D 100000's D:/ folder; started through WMI)
{
O=$1; D=100000; DF=100000.0000; TH=${THREADS:-5}
LV=D:/choptuik-i1098-raw-live; COMMIT=16166226
[ -n "$O" ] && [ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] || { echo "usage: HP= SITE= PY= d100000_resume_win2.sh OUT"; exit 1; }
[ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 1; }
T=$O/tools
TR=$O/tail_r
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "resume job rc $1"; exit $1; }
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
# the first tail's tools, as d100000_tail_win2.sh checked them
for f in kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693 kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 \
         kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157; do
  [ "$(git -C $LV hash-object --no-filters $T/${f%%:*})" = "${f#*:}" ] || { echo "tools/${f%%:*}: blob differs"; exit 3; }
done
[ -e $TR ] && { echo "$TR exists: a second restart needs its own plan"; exit 14; }
# the start: h13 after outer 1 and its preconditioner, copied so the resumed run's own step saves cannot touch them
S0=$O/tail/release_ls_h13_D${DF}_step.npz
for f in "$S0|988e01f600125bdc02f7d8e37d8ab90671400626" "${S0%.npz}_pc.npz|f2ff9cb7a22fccad7bf77119438e2e863f69428b"; do
  [ "$(git -C $LV hash-object --no-filters ${f%|*})" = "${f##*|}" ] || { echo "${f%|*}: blob differs"; exit 4; }
done
mkdir -p $TR/start $O/kstar
ST=$TR/start/h13_outer1.npz
cp $S0 $ST && cp ${S0%.npz}_pc.npz ${ST%.npz}_pc.npz || fin 4
[ "$(git -C $LV hash-object --no-filters $ST)" = 988e01f600125bdc02f7d8e37d8ab90671400626 ] || fin 4
log "resume armed: start h13 after outer 1 (blob 988e01f6, preconditioner f2ff9cb7), headroom $(headroom) GB"
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || fin 1
FIN=$TR/release_ls_h23_D$DF.npz
w=0
while [ "$(headroom)" -lt 80 ] 2>/dev/null; do
  [ $w -ge 96 ] && { log "resume: commit headroom stayed under 80 GB for 48 h ($(headroom) GB)"; fin 13; }
  [ $w = 0 ] && log "resume: commit headroom $(headroom) GB, under 80 GB: waiting (up to 48 h)"
  w=$((w + 1)); sleep 1800
done
log "resume: tail start at $TH threads, commit headroom $(headroom) GB"
PILOT="$TR/rls.log|products|216000" crun tail_r 1440000 $PY -u form_s.py release_ls $ST $TR \
  --harm 13,15,17,19,21,23 --kmax 23 --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk \
  --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT \
  >> $TR/rls.log 2>&1
log "resume tail rc $RC at $TH threads"
[ -s $FIN ] || fin 7
J=$TR/k_release_ls.jsonl
cat $O/tail/release_ls.jsonl $TR/release_ls.jsonl > $J
$PY $T/kmax_rule.py $J > $TR/kmax_rule.log 2>&1
log "kmax_rule rc $? ($(tail -1 $TR/kmax_rule.log | tr -d '\r'))"
# the k* stage: kstar_stage.sh v2 (raw blob 1c403787), inline, as in d100000_tail_win2.sh
K=15; KM=23
RK=$TR/release_ls_h${K}_D$DF.npz
[ -s $RK ] || fin 10
if ! grep -q "^gain_qd " $O/kstar/gain.log 2>/dev/null; then
  PYTHONPATH="$SITE;$HP" crun kgain 172800 $PY -u $T/kstar_gain.py $FIN --kfreeze $K --threads $TH > $O/kstar/gain.log 2>&1
fi
G=$(grep -oE "^gain_qd [0-9.e+-]+" $O/kstar/gain.log | awk '{print $2}')
[ -n "$G" ] || fin 11
PYTHONPATH="$SITE;$HP" $PY $T/kstar_summary.py $J $K $G $O/kstar/kstar.json >> $O/kstar/run.log 2>&1 || fin 12
if $PY -c "import json, sys; sys.exit(0 if json.load(open('$O/kstar/kstar.json'))['bound_before'] > 1e-27 else 1)"; then
  if [ ! -s $O/kstar/release_ls_h${K}_D$DF.npz ]; then
    crun kreconv 720000 $PY -u form_s.py release_ls $RK $O/kstar --harm $K --kmax $KM --jac qq --res od --tol 1e-62 \
      --tol_h 1e-50 --ddelta 1e-40 --threads $TH --outer 4 --inner_chord 0 --commit $COMMIT > $O/kstar/rls.log 2>&1
    log "kstar reconv rc $RC"
  fi
  $PY - $J $O/kstar/release_ls.jsonl $K >> $O/kstar/run.log 2>&1 <<'PYEOF' || fin 6
import json, sys
rec = lambda p: [json.loads(x) for x in open(p) if x.strip()]
fb = [r for r in rec(sys.argv[1]) if r.get("harm") == int(sys.argv[3]) and r.get("done")][-1]["F"]
f0 = rec(sys.argv[2])[0]["F"]
ok = f0 <= 100 * fb
print(f"k* system check: the re-converge starts at |F| {f0:.3e}, the tail released h{sys.argv[3]} at {fb:.3e}: "
      + ("the same system" if ok else "a different system (exit 6; kstar.json keeps the bound before)"))
sys.exit(0 if ok else 1)
PYEOF
  PYTHONPATH="$SITE;$HP" $PY $T/kstar_summary.py $J $K $G $O/kstar/kstar.json \
    $O/kstar/release_ls.jsonl $RK >> $O/kstar/run.log 2>&1 || fin 5
else
  log "k* bound within 1e-27: no re-converge"
fi
fin 0
}
