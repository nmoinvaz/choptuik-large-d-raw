#!/bin/bash
# test_kill_win2.sh [BASE]: tests kill_tail.ps1 and the hats script's wait on mock tails, on win2 itself (#1161, t5's gate 2).
# A mock tail has the real tail's shape and names: conhost --headless > cmd.exe /c d100000_tail.cmd > bash -c > bash
# d100000_tail_win2.sh > $PY -u form_s.py release_ls ... (a python that writes a heartbeat file each second), started by
# Win32_Process.Create as start_d100000_tail.ps1 starts the tail. It runs the hats script's own watch_h13, ps_walk and ps_kill
# (sourced with HATS_LIB=1) and kill_tail.ps1 (blob-checked) on those mocks only; the real tail is never an argument of any kill.
# The mock's python is started through $PY, the tail's venv python.exe: a launcher whose child is the interpreter, as on win2
# (the real tail: pid 20076 and its child 29056). M1 and M2 check that pair, that kill_tail lists the child and that it is gone by pid.
#   MD  decoy tail, same names and tag, running throughout: it must not be touched.
#   M1  the boundary line "h13 nk totals" present: watch_h13 returns, ps_kill ends the chain, leaves no process, writes no tail.done.
#   M2  the boundary line absent: watch_h13 never returns; nothing is ended or written; then ps_kill cleans it up.
#   M3  control: only the python is killed, so d100000_tail.cmd DOES write tail.done (shows that check can fail).
# Output: ok / control / FAIL lines (compared with test_kill_win2.expected, equal on every machine) and info lines (pids,
# times) in BASE/test_kill.out. Exit 0 only with no FAIL and the ok/control lines equal to the expected file.
#     PY=C:/Users/nathan/Source/venv-i1098/Scripts/python.exe bash test_kill_win2.sh [D:/choptuik-i1161-killtest]
# Env: HATS_SH, KILL_PS1, START_PS1 (default: beside this file), REAL_RUNLOG (the real tail's run.log, guarded and never
# killed; default the win2 one), EMU=1 (POSIX emulation of the Windows calls, the Mac self-test of this script's own checks;
# EMU_MUTATE=order|wide|noop|child plants a fault in the emulated kill, each must make this script fail).
HERE=$(cd "$(dirname "$0")" && pwd)
EMU=${EMU:-}
BASE=${1:-D:/choptuik-i1161-killtest}
LIB=${HATS_SH:-$HERE/d100000_hats_win2.sh}
KILL_PS1=${KILL_PS1:-$HERE/kill_tail.ps1}
START_PS1=${START_PS1:-$HERE/start_d100000_hats.ps1}
EXPECTED=${EXPECTED:-$HERE/test_kill_win2.expected}
[ -n "$PY" ] || { echo "usage: PY=<the tail's python> bash test_kill_win2.sh [BASE]"; exit 1; }
if [ -n "$EMU" ]; then REAL_RUNLOG=${REAL_RUNLOG:-}; else REAL_RUNLOG=${REAL_RUNLOG-D:/choptuik-i1098-raw-live/I1098-win2/ladder/D100000/run.log}; fi
mkdir -p "$BASE/ps" || exit 1
if [ -n "$EMU" ]; then  # the venv python.exe launcher: a process whose child is the interpreter
  REALPY=$PY; PY=$BASE/pylauncher.sh
  printf '%s\n' '#!/bin/bash' "\"$REALPY\" \"\$@\" &" 'c=$!' 'wait $c' > "$PY"; chmod +x "$PY"
fi
RES=$BASE/test_kill.out; : > "$RES"
NF=0
out() { echo "$*" | tee -a "$RES"; }
ok() { out "ok $*"; }
fail() { out "FAIL $*"; NF=$((NF + 1)); }
chk() { local d=$1; shift; if "$@"; then ok "$d"; else fail "$d"; fi; }
wpath() { if [ -n "$EMU" ]; then echo "$1"; else cygpath -w "$1"; fi; }
mpath() { if [ -n "$EMU" ]; then echo "$1"; else cygpath -m "$1"; fi; }
PSF="powershell.exe -NoProfile -ExecutionPolicy Bypass -File"

# ---- the Windows-specific operations (each has a POSIX emulation for the Mac self-test)
cat > "$BASE/ps/launch.ps1" <<'EOF'
param([string]$Cmd, [string]$Dir)
$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = "conhost.exe --headless cmd.exe /c $Cmd"; CurrentDirectory = $Dir }
"{0} {1}" -f $r.ProcessId, $r.ReturnValue
EOF
cat > "$BASE/ps/procs.ps1" <<'EOF'
param([string]$Pat)
Get-CimInstance Win32_Process | Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -match $Pat } | ForEach-Object { '{0} {1}' -f $_.ProcessId, $_.Name }
EOF
cat > "$BASE/ps/pidinfo.ps1" <<'EOF'
param([int]$Id)
$p = Get-CimInstance Win32_Process -Filter "ProcessId=$Id"
if ($p) { '{0} {1} {2}' -f $p.Name, $p.CreationDate.ToString('o'), ($p.CommandLine -replace '\s+', ' ') }
EOF
cat > "$BASE/ps/kids.ps1" <<'EOF'
param([int]$Id)
$all = Get-CimInstance Win32_Process
$seen = @{ $Id = 1 }
$front = @($Id)
while ($front.Count -gt 0) {
    $next = @()
    foreach ($f in $front) {
        foreach ($c in $all) {
            if (($c.ParentProcessId -eq $f) -and (-not $seen.ContainsKey([int]$c.ProcessId))) { $seen[[int]$c.ProcessId] = 1; $next += [int]$c.ProcessId; '{0} {1}' -f $c.ProcessId, $c.Name }
        }
    }
    $front = $next
}
EOF
w_launch() {  # starts $OD's d100000_tail.cmd as the tail is started; echoes the cmd.exe pid, rc 0 when it started
  if [ -n "$EMU" ]; then
    (cd "$OD"; nohup bash "$OD/d100000_tail.cmd" > /dev/null 2>&1 < /dev/null &)
    sleep 1; pgrep -f "bash $OD/d100000_tail.cmd" | head -1
  else
    local r; r=$($PSF "$(wpath $BASE/ps/launch.ps1)" -Cmd "$(wpath $OD)\\d100000_tail.cmd" -Dir "$(wpath $OD)" | tr -d '\r')
    echo "${r%% *}"; [ "${r##* }" = 0 ]
  fi
}
w_procs() {  # ID: pid of every process whose command line holds that mock tree's path
  local pat="${BASE//\//.}.$1.ladder.D100000"  # this BASE only; "." stands for / and \
  if [ -n "$EMU" ]; then ps -axo pid=,command= | awk -v p="$pat" '$0 ~ p && $0 !~ /awk|grep|test_kill_win2/ {print $1}'
  else $PSF "$(wpath $BASE/ps/procs.ps1)" -Pat "$pat" | tr -d '\r' | awk '{print $1}'; fi
}
w_info() {  # PID: name, creation time and command line, empty when it is gone
  if [ -n "$EMU" ]; then ps -o lstart=,command= -p "$1" 2> /dev/null
  else $PSF "$(wpath $BASE/ps/pidinfo.ps1)" -Id "$1" | tr -d '\r'; fi
}
w_kids() {  # PID: "pid name" of every descendant
  if [ -n "$EMU" ]; then emu_desc "$1"; else $PSF "$(wpath $BASE/ps/kids.ps1)" -Id "$1" | tr -d '\r'; fi
}
w_killtree() { if [ -n "$EMU" ]; then emu_tree "$1"; else MSYS2_ARG_CONV_EXCL='*' taskkill /T /F /PID "$1" > /dev/null 2>&1; fi; }
w_killpid() { if [ -n "$EMU" ]; then kill -9 "$1" 2> /dev/null; else MSYS2_ARG_CONV_EXCL='*' taskkill /F /PID "$1" > /dev/null 2>&1; fi; }
emu_kids() { pgrep -P "$1" 2> /dev/null; }
emu_tree() { local c; for c in $(emu_kids "$1"); do emu_tree "$c"; done; kill -9 "$1" 2> /dev/null; }
emu_tree_nk() { local c; [ "$1" = "$EPY" ] || for c in $(emu_kids "$1"); do emu_tree_nk "$c"; done; kill -9 "$1" 2> /dev/null; }  # the old kill: the python's child is not reached
emu_desc() { local c n; for c in $(emu_kids "$1"); do n=$(ps -o comm= -p "$c" 2> /dev/null); echo "$c ${n##*/}"; emu_desc "$c"; done; }
emu_chain() {  # kill_tail.ps1's walk in POSIX: EPY, ETOP, ECMD from $O/run.log; rc 2 when no tail is running
  EPY=$(grep -a 'tail: root pid' "$O/run.log" 2> /dev/null | tail -1 | sed 's/.*root pid \([0-9]*\).*/\1/')
  [ -n "$EPY" ] || { echo 'NOT RUNNING: no "tail: root pid" line in run.log'; return 2; }
  ps -p "$EPY" > /dev/null 2>&1 || { echo "NOT RUNNING: pid $EPY is gone"; return 2; }
  ps -o command= -p "$EPY" | grep -q 'form_s\.py release_ls' && ps -o command= -p "$EPY" | grep -q 'ladder/D100000/tail' || { echo "NOT RUNNING: pid $EPY is not the tail's form_s.py"; return 2; }
  ETOP=; ECMD=; local q=$EPY c
  while [ -n "$q" ] && [ "$q" -gt 1 ]; do
    c=$(ps -o command= -p "$q")
    case "$c" in *d100000_tail.cmd*) ECMD=$q; break;; *d100000_tail_win2.sh*) ETOP=$q;; esac
    q=$(ps -o ppid= -p "$q" | tr -d ' ')
  done
  [ -n "$ETOP" ] || { echo 'NO bash.exe of d100000_tail_win2.sh above the python'; return 3; }
  EKIDS=$(emu_desc "$EPY" | awk '{print $1}' | tr '\n' ' ')
  echo "python $EPY; script bash $ETOP; cmd.exe ${ECMD:-not in the chain}"
  local kl; kl=$(emu_desc "$EPY" | awk '{printf "%s%s %s", (NR > 1 ? ", " : ""), $1, $2}')
  echo "children of the python: ${kl:-none}"
}
emu_walk() { emu_chain; }
emu_kill() {
  emu_chain || return $?
  case "${EMU_MUTATE:-}" in
    noop) echo "ended cmd.exe $ECMD, not its tree"; echo 'all of the python, its bash chain and the cmd.exe ended'; return 0;;
    order) emu_tree "$ETOP"; sleep 1; [ -n "$ECMD" ] && kill -9 "$ECMD";;
    wide) [ -n "$ECMD" ] && kill -9 "$ECMD"; emu_tree "$ETOP"; for p in $(w_procs MD); do kill -9 "$p" 2> /dev/null; done;;
    child) [ -n "$ECMD" ] && { kill -9 "$ECMD"; echo "ended cmd.exe $ECMD, not its tree"; }; emu_tree_nk "$ETOP"; EKIDS=;;
    *) [ -n "$ECMD" ] && { kill -9 "$ECMD"; echo "ended cmd.exe $ECMD, not its tree"; }; emu_tree "$ETOP";;
  esac
  sleep 2
  local left= p
  for p in $EPY $ETOP $ECMD $EKIDS; do ps -p "$p" > /dev/null 2>&1 && left="$left $p"; done
  [ -z "$left" ] || { echo "STILL RUNNING: pids$left"; return 4; }
  echo 'all of the python, its bash chain and the cmd.exe ended'
}

# ---- the library: the hats script's own log, crun, watch_h13, ps_walk, ps_kill
export HATS_LIB=1 CRUN_POLL=1
. "$LIB"
if [ -n "$EMU" ]; then ps_walk() { emu_walk; }; ps_kill() { emu_kill; }; fi
blob() { git hash-object --no-filters "$1"; }
out "info start $(date -u '+%F %H:%M:%S') UTC, host $(hostname), BASE $BASE, lib blob $(blob "$LIB"), kill_tail.ps1 blob $(blob "$KILL_PS1")"
chk "setup: kill_tail.ps1 is the blob the hats script pins" [ "$(blob "$KILL_PS1")" = "$P_KILL" ]
chk "setup: the hats script is the blob start_d100000_hats.ps1 pins" grep -q "$(blob "$LIB")" "$START_PS1"
[ $NF = 0 ] || { out "FAIL setup: wrong files, nothing started"; exit 1; }

layout() {  # ID: a mock tree BASE/ID/ladder/D100000 with the real names
  M=$1; OD=$BASE/$M/ladder/D100000; HPD=$BASE/$M/hp
  mkdir -p "$OD/tools" "$OD/tail" "$OD/hats" "$HPD"
  cp "$KILL_PS1" "$OD/tools/kill_tail.ps1"
  : > "$OD/run.log"; : > "$OD/tail/rls.log"
  cat > "$HPD/form_s.py" <<'EOF'
import os, sys, time
tl = sys.argv[3]
print("release_ls from", sys.argv[2], ": mock", flush=True)
t0 = time.time()
while time.time() - t0 < 900:  # its own cap: a failed cleanup leaves no python behind
    with open(os.path.join(tl, "heartbeat"), "a") as f:
        f.write("%d\n" % time.time())
    time.sleep(1)
EOF
  cat > "$OD/d100000_tail_win2.sh" <<'EOF'
#!/bin/bash
# mock of d100000_tail_win2.sh (test_kill_win2.sh): the tail's process chain, form_s.py is a heartbeat
export HATS_LIB=1 CRUN_POLL=1
. "$MOCK_LIB"
O=$1; TL=$O/tail
cd "$HP" || exit 1
crun tail 900 $PY -u form_s.py release_ls $TL/h13_M48_ph.npz $TL --harm 13,15 >> $TL/rls.log 2>&1
log "tail rc $RC"
log "tail job rc $RC"
exit $RC
EOF
  local ob; ob=$(wpath "$OD")
  if [ -n "$EMU" ]; then
    printf '%s\n' "bash -c \"export HP=$HPD PY=$PY MOCK_LIB=$LIB; cd $OD && bash d100000_tail_win2.sh $OD\" >> $OD/tail_driver.log 2>&1" \
      ": > $OD/tail.done" > "$OD/d100000_tail.cmd"
  else
    printf '%s\r\n' '@echo off' \
      "start \"\" /wait /b \"C:\\Program Files\\Git\\bin\\bash.exe\" -c \"export PATH=/usr/bin:/bin:/mingw64/bin:\$PATH HP=$HPD PY=$PY THREADS=5 MOCK_LIB=$(mpath "$LIB"); cd $(cygpath -u "$OD") && bash d100000_tail_win2.sh $OD\" 1>> $ob\\tail_driver.log 2>&1" \
      "type nul > $ob\\tail.done" > "$OD/d100000_tail.cmd"
  fi
}
root_pid() { grep -a 'tail: root pid' "$OD/run.log" | tail -1 | sed 's/.*root pid \([0-9]*\).*/\1/'; }
hb_size() { wc -c < "$OD/tail/heartbeat" 2> /dev/null || echo 0; }
hb_grows() { local a b; a=$(hb_size); sleep 4; b=$(hb_size); [ "$b" -gt "$a" ]; }
hb_stopped() { local a b; a=$(hb_size); sleep 6; b=$(hb_size); [ "$a" = "$b" ]; }
start_tail() {  # ID: lay out, launch, wait for the root pid line and a growing heartbeat
  layout "$1"
  CMDPID=$(w_launch) || { fail "$1 launch: Win32_Process.Create did not start it"; return 1; }
  local i=0
  while [ -z "$(root_pid)" ] && [ $i -lt 60 ]; do sleep 1; i=$((i + 1)); done
  PYP=$(root_pid)
  [ -n "$PYP" ] && sleep 3 && hb_grows || { fail "$1 launch: no root pid line or no heartbeat"; return 1; }
  out "info $1 cmd.exe pid $CMDPID, python root pid $PYP"
  O=$OD; T=$O/tools; HT=$O/hats; TL=$O/tail; POLL=1
  return 0
}
bounded() {  # SECS FUNC: FUNC in a subshell; 124 when it still runs after SECS s (then ended)
  local s=$1; shift; ( "$@" ) > /dev/null 2>&1 &
  local p=$! i=0
  while kill -0 $p 2> /dev/null && [ $i -lt $s ]; do sleep 1; i=$((i + 1)); done
  if kill -0 $p 2> /dev/null; then kill $p 2> /dev/null; wait $p 2> /dev/null; return 124; fi
  wait $p
}
wait_boundary() { watch_h13; echo reached > "$O/reached"; }

# ---- guards: the decoy and the real tail
DECOY_PY=; DECOY_INFO=; DECOY_OD=; REAL_PID=; REAL_INFO=
guards() {  # PHASE
  local n=0 now
  if [ -n "$DECOY_PY" ]; then
    now=$(w_info "$DECOY_PY")
    [ "$now" = "$DECOY_INFO" ] || n=1
    local a b; a=$(wc -c < "$DECOY_OD/tail/heartbeat"); sleep 3; b=$(wc -c < "$DECOY_OD/tail/heartbeat")
    [ "$b" -gt "$a" ] || n=1
    [ ! -e "$DECOY_OD/tail.done" ] && [ ! -e "$DECOY_OD/hats.took_over" ] || n=1
  fi
  chk "$1: the decoy tail (a second mock, same names and tag) was not touched" [ $n = 0 ]
  if [ -n "$REAL_PID" ]; then
    now=$(w_info "$REAL_PID")
    if [ "$now" = "$REAL_INFO" ]; then out "info $1 the real tail (pid $REAL_PID) is alive and unchanged"; else fail "$1 the real tail changed: '$now'"; fi
  fi
}
gone() {  # ID: no process of that mock tree is left
  local l; l=$(w_procs "$1" | tr '\n' ' ')
  [ -z "${l// /}" ] || out "info $1 left: $l"
  [ -z "${l// /}" ]
}
cleanup() {  # whatever the mock trees still hold, by the mock path only
  local m p
  for m in M1 M2 M3 MD; do for p in $(w_procs $m); do w_killpid "$p"; done; done
}
trap 'cleanup; exit 130' INT TERM

run_all() {
# ---- the real tail: recorded, never an argument of a kill
if [ -n "$REAL_RUNLOG" ]; then
  REAL_PID=$(grep -a 'tail: root pid' "$REAL_RUNLOG" 2> /dev/null | tail -1 | sed 's/.*root pid \([0-9]*\).*/\1/')
  [ -n "$REAL_PID" ] && REAL_INFO=$(w_info "$REAL_PID")
  if [ -n "$REAL_INFO" ]; then out "info the real tail: pid $REAL_PID, ${REAL_INFO:0:150}"; else out "info no real tail is running (pid '${REAL_PID}'): nothing to guard"; REAL_PID=; fi
fi
start_tail MD || { out "FAIL the decoy did not start"; return 1; }
DECOY_PY=$PYP; DECOY_OD=$OD; DECOY_INFO=$(w_info "$DECOY_PY")
[ "$DECOY_PY" != "$REAL_PID" ] || { out "FAIL the decoy's pid is the real tail's"; return 1; }
ok "decoy: started by Win32_Process.Create as conhost > cmd.exe /c d100000_tail.cmd, heartbeat grows"

# ---- M1: boundary line present
start_tail M1 && {
  [ "$PYP" != "$REAL_PID" ] && [ "$PYP" != "$DECOY_PY" ] || { out "FAIL M1's pid is another tail's"; return 1; }
  ok "M1: started by Win32_Process.Create as conhost > cmd.exe /c d100000_tail.cmd, heartbeat grows"
  KIDS=$(w_kids "$PYP"); CK=$(echo "$KIDS" | awk 'NF {print $1; exit}')
  out "info M1 python $PYP, its descendants: $(echo "$KIDS" | tr '\n' '|')"
  chk "M1: the mock's python is a launcher with one python child, as the real tail's two pythons" bash -c '[ "$(echo "$1" | grep -c .)" = 1 ] && echo "$1" | grep -qiE "^[0-9]+ python"' _ "$KIDS"
  w=$(ps_walk); rw=$?
  out "info M1 walk: $(echo "$w" | tr '\n' '|' | cut -c1-400)"
  chk "M1: ps_walk finds python, script bash and cmd.exe, ends nothing (rc 0)" bash -c '[ "$1" = 0 ] && echo "$2" | grep -qE "^python [0-9]+; script bash [0-9]+; cmd.exe [0-9]+$"' _ "$rw" "$w"
  chk "M1: ps_walk lists the python's child" bash -c '[ -n "$3" ] && echo "$2" | grep -qE "^children of the python:( |.*, )$3 [Pp]ython"' _ "$rw" "$w" "$CK"
  echo "  h13 nk totals: mock, the boundary line" >> "$TL/rls.log"
  bounded 15 watch_h13; rwh=$?
  chk "M1: watch_h13 returns on the boundary line" [ $rwh = 0 ]
  chk "M1: the heartbeat still grows before the kill" hb_grows
  : > "$O/hats.took_over"
  ps_kill > "$HT/kill.log" 2>&1; rk=$?
  out "info M1 kill.log: $(tr '\n' '|' < "$HT/kill.log" | cut -c1-500)"
  chk "M1: ps_kill rc 0" [ $rk = 0 ]
  chk "M1: kill_tail ended cmd.exe first, not its tree" grep -qE '^ended cmd.exe [0-9]+, not its tree' "$HT/kill.log"
  chk "M1: kill_tail names the child it had to end" bash -c '[ -n "$2" ] && grep -qE "^children of the python:( |.*, )$2 [Pp]ython" "$1"' _ "$HT/kill.log" "$CK"
  chk "M1: kill_tail reports the python, its bash chain and the cmd.exe ended" grep -q '^all of the python, its bash chain and the cmd.exe ended' "$HT/kill.log"
  sleep 20
  chk "M1: the python's child is gone, by its pid" bash -c '[ -n "$1" ] && [ -z "$2" ]' _ "$CK" "$(w_info "$CK")"
  chk "M1: no process of the mock tree is left" gone M1
  chk "M1: the heartbeat stopped" hb_stopped
  chk "M1: no tail.done 20 s after the kill" [ ! -e "$OD/tail.done" ]
  ps_walk > /dev/null 2>&1; rw2=$?
  chk "M1: ps_walk after the kill finds no tail (rc 2)" [ $rw2 = 2 ]
  guards M1
}

# ---- M2: boundary line absent
start_tail M2 && {
  ok "M2: started by Win32_Process.Create as conhost > cmd.exe /c d100000_tail.cmd, heartbeat grows"
  PINFO=$(w_info "$PYP"); CK2=$(w_kids "$PYP" | awk 'NF {print $1; exit}'); CINFO=$(w_info "$CK2")
  n=$(w_procs M2 | wc -l)
  out "info M2 processes of its tree: $n"
  chk "control M2: the process detector sees the live mock's processes (so M1's 'none left' can fail)" [ "$n" -ge 3 ]
  bounded 30 wait_boundary; rwb=$?
  chk "M2: watch_h13 waits 30 s on the absent boundary and does not return" [ $rwb = 124 ]
  chk "M2: nothing after watch_h13 ran (the takeover is not reached)" [ ! -e "$O/reached" ]
  ps_walk > /dev/null 2>&1; rw=$?
  chk "M2: ps_walk finds the chain intact (rc 0)" [ $rw = 0 ]
  chk "M2: the python is the same process (creation time and command line)" [ "$(w_info "$PYP")" = "$PINFO" ]
  chk "M2: the python's child is the same process (pid, creation time, command line)" bash -c '[ -n "$1" ] && [ "$1" = "$2" ]' _ "$CINFO" "$(w_info "$CK2")"
  chk "M2: the heartbeat grows" hb_grows
  chk "M2: no tail.done, no hats.took_over" bash -c '[ ! -e "$1/tail.done" ] && [ ! -e "$1/hats.took_over" ]' _ "$OD"
  guards M2
  ps_kill > "$HT/kill.log" 2>&1; rk=$?
  chk "M2: the cleanup ps_kill rc 0" [ $rk = 0 ]
  sleep 20
  chk "M2: no tail.done after the cleanup" bash -c '[ ! -e "$1/tail.done" ]' _ "$OD"
  chk "M2: the python's child is gone after the cleanup, by its pid" bash -c '[ -n "$1" ] && [ -z "$2" ]' _ "$CK2" "$(w_info "$CK2")"
  chk "M2: no process of the mock tree is left after the cleanup" gone M2
}

# ---- M3: control, only the python killed
start_tail M3 && {
  w_killtree "$PYP"
  i=0; while [ ! -e "$OD/tail.done" ] && [ $i -lt 60 ]; do sleep 1; i=$((i + 1)); done
  if [ -e "$OD/tail.done" ]; then out "control M3: killing only the python lets d100000_tail.cmd write tail.done (so the 'no tail.done' check can fail)"
  else fail "control M3: no tail.done after the python alone was killed"; fi
  sleep 5
  gone M3 || fail "control M3: processes left"
  guards M3
}

# ---- the decoy's end, and the verdict
O=$DECOY_OD; T=$O/tools; HT=$O/hats; TL=$O/tail
ps_kill > "$HT/kill.log" 2>&1; rk=$?
chk "decoy: ended at the end by ps_kill (rc 0)" [ $rk = 0 ]
sleep 5
gone MD || fail "decoy: processes left"
if [ -n "$REAL_PID" ]; then
  now=$(w_info "$REAL_PID")
  if [ "$now" = "$REAL_INFO" ]; then out "info end: the real tail (pid $REAL_PID) is alive and unchanged"; else fail "end: the real tail changed: '$now'"; fi
fi
grep -E '^(ok|control|FAIL) ' "$RES" > "$RES.cmp"
if [ $NF = 0 ] && diff "$EXPECTED" "$RES.cmp" > "$RES.diff"; then
  out "PASS: no FAIL, $(wc -l < "$RES.cmp" | tr -d ' ') ok/control lines equal to $(basename "$EXPECTED")"; return 0
fi
out "FAILED: $NF FAIL lines; diff against $(basename "$EXPECTED") ($RES.diff):"; cat "$RES.diff"
return 1
}
run_all; RC=$?
cleanup
exit $RC
