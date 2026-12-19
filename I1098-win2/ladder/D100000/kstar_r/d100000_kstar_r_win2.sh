#!/bin/bash
# #1098 on win2 (coordinator, 2026-12-19): D 100000's k* stage rerun. resume2's inline k* stage (kstar_stage.sh v2 with
# kstar_summary.py v1) stopped with "resume2 job rc 12": tail_r2's h15 ended at release_ls's Delta floor at outer 1 (done
# false, ddelta_floor 2.21e-23), which v1 does not take as h15's record ("no release record of h15"). This is D 50000's fix
# (I1098-mm5/ladder/D50000/kstar_r): kstar_summary.py v2 takes that floor record as F_before, and the guard reads it with
# the same f_before(). gain.log is the finished kgain run's (../kstar, the same final state). The re-converge is resume2's
# kreconv (qq Jacobian, od residual, tol 1e-62, tol_h 1e-50, ddelta 1e-40, outer 4, no NK) under resume2's crun, cap
# 720000 s, pilot: rls.log's first "harmonic-15 step" line (outer 0's target step) within 216000 s. The tail folders are read only. The last act writes
# "job rc N" to OUT/kstar_r/run.log.
#     HP= SITE= PY= [THREADS=10] d100000_kstar_r_win2.sh OUT     (OUT: D 100000's D:/ folder; started through WMI)
{
O=$1; DF=100000.0000; TH=${THREADS:-10}; K=15; KM=23
LV=D:/choptuik-i1098-raw-live; COMMIT=16166226
[ -n "$O" ] && [ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] || { echo "usage: HP= SITE= PY= d100000_kstar_r_win2.sh OUT"; exit 1; }
[ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 1; }
KR=$O/kstar_r; T=$KR/tools; TR=$O/tail_r2
J=$TR/k_release_ls.jsonl; RK=$TR/release_ls_h${K}_D$DF.npz
log() { echo "$* $(date -u +%H:%M:%S)" >> $KR/run.log; }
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
headroom() {  # commit headroom in GB (the limit less the commit charge), as mem_watch.ps1 reads it
  powershell.exe -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'
}
H() { git -C $LV hash-object --no-filters "$1"; }
[ -e $KR/rls.log ] && { echo "$KR/rls.log exists: a restart needs its own plan"; exit 14; }
for f in "$T/kstar_summary.py|061c586a9867fd4b1a3bd05dd31a4bfdaac27277" "$KR/gain.log|3f73732a484cd06f0cb1541d9248a350ca37a992" \
         "$J|a638235df0012c10acd27c00afcfe3aaad6fdf84" "$RK|37444e974e88dc89ee7c188bd4f31841f1b96eb1"; do
  [ "$(H ${f%|*})" = "${f##*|}" ] || { echo "${f%|*}: blob differs"; exit 3; }
done
log "k* rerun armed: h$K state blob 37444e97, kmax $KM, $TH threads, headroom $(headroom) GB"
G=$(grep -oE "^gain_qd [0-9.e+-]+" $KR/gain.log | awk '{print $2}')
[ -n "$G" ] || fin 11
PYTHONPATH="$SITE;$HP" $PY $T/kstar_summary.py $J $K $G $KR/kstar.json >> $KR/run.log 2>&1 || fin 12
$PY -c "import json, sys; sys.exit(0 if json.load(open('$KR/kstar.json'))['bound_before'] > 1e-27 else 1)" \
  || { log "k* bound within 1e-27: no re-converge"; fin 0; }
w=0
while [ "$(headroom)" -lt 60 ] 2>/dev/null; do
  [ $w -ge 96 ] && { log "commit headroom stayed under 60 GB for 48 h ($(headroom) GB)"; fin 13; }
  [ $w = 0 ] && log "commit headroom $(headroom) GB, under 60 GB: waiting (up to 48 h)"
  w=$((w + 1)); sleep 1800
done
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || fin 1
PILOT="$KR/rls.log|harmonic-15 step|216000" crun kreconv 720000 $PY -u form_s.py release_ls $RK $KR --harm $K --kmax $KM \
  --jac qq --res od --tol 1e-62 --tol_h 1e-50 --ddelta 1e-40 --threads $TH --outer 4 --inner_chord 0 --commit $COMMIT \
  > $KR/rls.log 2>&1
log "kstar reconv rc $RC"
[ -s $KR/release_ls.jsonl ] || fin 7
$PY - $J $KR/release_ls.jsonl $K $T >> $KR/run.log 2>&1 <<'PYEOF' || fin 6
import json, sys
sys.path.insert(0, sys.argv[4])
from kstar_summary import f_before
rec = lambda p: [json.loads(x) for x in open(p) if x.strip()]
fb = f_before(rec(sys.argv[1]), int(sys.argv[3]))[0]
f0 = rec(sys.argv[2])[0]["F"]
ok = f0 <= 100 * fb
print(f"k* system check: the re-converge starts at |F| {f0:.3e}, the tail's h{sys.argv[3]} record is at {fb:.3e}: "
      + ("the same system" if ok else "a different system (exit 6; kstar.json keeps the bound before)"))
sys.exit(0 if ok else 1)
PYEOF
PYTHONPATH="$SITE;$HP" $PY $T/kstar_summary.py $J $K $G $KR/kstar.json $KR/release_ls.jsonl $RK >> $KR/run.log 2>&1 || fin 5
fin 0
}
