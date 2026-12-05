#!/bin/bash
# test_hats_mock.sh: the takeover logic of d100000_hats_win2.sh on a Mac, against a mock tail. Run from anywhere:
#   bash test_hats_mock.sh WORKDIR HP SITE PY START.npz CSV OLDSCRIPT RAWGIT
#     WORKDIR   empty or new directory (everything is written there)
#     HP SITE PY   as the script's; HP is any hp checkout with patch_hats's imports (its HEAD stands in for commit 16166226)
#     START.npz    D 100000's h13_M48_ph.npz (raw I1098-win2/ladder/D100000/tail, blob 46a18250), the tail's start state: it
#                  stands in for the h13 stage's state too, since h15 and h17 are held at the patch in both
#     CSV          I1161-mm5/refit_d100000.csv (blob 1795b1dd)    OLDSCRIPT  d100000_tail_win2.sh (blob 9305a3a8)
#     RAWGIT       a clone of the raw repository that has the old tools' blobs (kmax_rule ea7e4776, kstar_gain e74b4fc7, kstar_summary 8e22d799)
# Real: the script's own functions, patch_hats.py and patch_hats_check.py on the real state with the real far rows, the blob
# pins (a local origin with the tools at the paths they have in the raw repository), h13_ready on real zip files, crun.
# Stubs: the tail's processes and kill_tail.ps1 (ps_walk, ps_kill: a sleep process), headroom, form_s.py (records its
# arguments), hats_reconverge.py, hats_resid.py, and the tail's end (diffed against the old script instead).
# NOT tested here: kill_tail.ps1, taskkill, conhost, Win32_Process.Create and the .cmd (Windows only; -DryRun on win2).
# Every scenario names what it must do and what it must not; a check that cannot fail is not one: the last scenarios
# mutate the script (a tool pin, the old-value check's input) and expect the failure.
W=$(mkdir -p "${1:?WORKDIR}" && cd "$1" && pwd); HP=$(cd "${2:?HP}" && pwd); SITE=$3; PY=$4; ST=$5; CSV=$6; OLD=$7; RAWGIT=$8
H=$(cd "$(dirname "$0")/.." && pwd)
SCRIPT=$H/win2/d100000_hats_win2.sh
NFAIL=0; NOK=0
mkdir -p "$W/trash"
trash() { [ -e "$1" ] && mv "$1" "$W/trash/$(date +%s)_$RANDOM"; return 0; }
ok() { if [ "$2" = 0 ]; then NOK=$((NOK + 1)); echo "ok    $1"; else NFAIL=$((NFAIL + 1)); echo "FAIL  $1"; fi; }
has() { grep -q -- "$2" "$1" 2>/dev/null; }
hasnt() { ! grep -q -- "$2" "$1" 2>/dev/null; }

# ---- local origin and clone: the paths of the raw repository, the old tools at a commit of their own
trash "$W/origin.git"; trash "$W/seed"; trash "$W/lv"
git init -q --bare "$W/origin.git" && git clone -q "$W/origin.git" "$W/seed" 2>/dev/null
( cd "$W/seed" && git checkout -q -b main 2>/dev/null
  mkdir -p I1098-mac-a/tools
  git -C "$RAWGIT" cat-file -p ea7e47764830fba3a851916e844ecb5511c89693 > I1098-mac-a/tools/kmax_rule.py
  git -C "$RAWGIT" cat-file -p e74b4fc7464175341dc0b9a77e60507eeccf4363 > I1098-mac-a/tools/kstar_gain.py
  git -C "$RAWGIT" cat-file -p 8e22d799c3822f57919018f60b63beb59bded157 > I1098-mac-a/tools/kstar_summary.py
  git add -A && git -c user.email=t@t -c user.name=t commit -q -m old-tools && git tag oldtools
  mkdir -p I1161-mm5/hats/tools I1161-mm5/hats/win2 && cp "$H"/tools/*.py I1161-mm5/hats/tools/ && cp "$H"/win2/kill_tail.ps1 I1161-mm5/hats/win2/ \
    && cp "$CSV" I1161-mm5/refit_d100000.csv
  git add -A && git -c user.email=t@t -c user.name=t commit -q -m hats && git push -q origin main oldtools 2>/dev/null ) || { echo "setup of the mock origin failed"; exit 2; }
git clone -q "$W/origin.git" "$W/lv" 2>/dev/null; git -C "$W/lv" fetch -q origin tag oldtools 2>/dev/null
for f in kmax_rule.py kstar_gain.py kstar_summary.py; do git -C "$W/lv" show oldtools:I1098-mac-a/tools/$f > /dev/null || { echo "no old tool $f"; exit 2; }; done
OLDTC=$(git -C "$W/lv" rev-parse oldtools)
HC=$(git -C "$HP" rev-parse HEAD | cut -c1-8)
mkdir -p "$W/shim"
cat > "$W/shim/taskkill" <<'EOF'
#!/bin/bash
# /T /F /PID N -> kill -9 N and its children
while [ $# -gt 0 ]; do [ "$1" = /PID ] && pid=$2; shift; done
pkill -9 -P $pid 2>/dev/null; kill -9 $pid 2>/dev/null; exit 0
EOF
chmod +x "$W/shim/taskkill"
cat > "$W/stub_form_s.py" <<'EOF'
import os, sys, time
open(os.environ["MOCK_ARGS"], "a").write(" ".join(sys.argv[1:]) + "\n")
print("h15 outer 0 (qq Jacobian) starts", flush=True)
sys.exit(int(os.environ.get("MOCK_FORMS_RC", "0")))
EOF
cat > "$W/stub_reconv.py" <<'EOF'
import os, shutil, sys, time
hp, hs, hr, k = sys.argv[1:5]
mode = os.environ.get("MOCK_RECONV", "ok")
if mode == "sleep":
    time.sleep(600)
if mode == "fail":
    print("FAIL: no held solution; nothing written"); sys.exit(1)
shutil.copy(hs, hr)
import numpy as np
np.savez(hr[:-4] + "_pc.npz", x=np.arange(3))
print("saved", hr)
EOF
cat > "$W/stub_resid.py" <<'EOF'
import os, sys
if not os.path.exists(sys.argv[2]): print("no state"); sys.exit(1)
print("target |F|", os.environ.get("MOCK_F", "4.9e-57"))
EOF

# ---- one scenario: a folder with the tail's files and a mock tail process
mk() {  # NAME: sets O, the tail's folder; MOCK_* are read from the environment of the caller
  O=$W/$1; trash "$O"; mkdir -p $O/tail $O/kstar
  cp "$ST" $O/tail/h13_M48_ph.npz
  : > $O/run.log; echo "tail: root pid 1, cap 1 s" >> $O/run.log
  ( sleep 3000 > /dev/null 2>&1 & echo $! > $O/mock_tail.pid )
  [ -d "$W/s1/tools" ] && cp -R "$W/s1/tools" $O/tools
  [ -f "$W/s1/hats/refit_d100000.csv" ] && mkdir -p $O/hats && cp "$W/s1/hats/refit_d100000.csv" $O/hats/
}
h13files() {  # [bad]: the h13 stage's files as release_ls leaves them; bad = a truncated preconditioner
  cp "$ST" $O/tail/release_ls_h13_D100000.0000.npz
  if [ "$1" = bad ]; then head -c 1000 "$W/stub_pc.npz" > $O/tail/release_ls_h13_D100000.0000_pc.npz
  else cp "$W/stub_pc.npz" $O/tail/release_ls_h13_D100000.0000_pc.npz; fi
  echo '{"harm": 13, "outer": 0, "F": 4.9e-57, "Delta": "1.6", "dDelta_full": 1e-27, "done": true}' > $O/tail/release_ls.jsonl
  echo "  h13 nk totals: 3 solves" > $O/tail/rls.log
}
$PY -c "import numpy as np; np.savez('$W/stub_pc.npz', x=np.arange(100000.0))"
alive() { kill -0 $(cat $O/mock_tail.pid) 2>/dev/null; }
reap() { kill $(cat $O/mock_tail.pid) 2>/dev/null; true; }
run() {  # [main|take]: the script's functions with the stubs; its output to $O/out.log; returns the script's exit code
  ( MOCK_OUT=$O; export HATS_LIB=1 HP SITE PY LV=$W/lv HATS_TC2=$OLDTC HATS_COMMIT=$HC POLL=${POLL:-1} RETRY_S=${RETRY_S:-1} \
           CRUN_POLL=1 HEAD_POLL=0.05 FORMS=$W/stub_form_s.py RECONV=$W/stub_reconv.py RESID=$W/stub_resid.py MOCK_ARGS=$O/stub_args.txt \
           PATH="$W/shim:$PATH"
    . "${SCRIPT_USED:-$SCRIPT}"; O=$MOCK_OUT
    ps_walk() { if alive; then echo "python $(cat $O/mock_tail.pid)"; return 0; fi; echo "NOT RUNNING"; return 2; }
    ps_kill() { echo "mock kill"; [ -n "$MOCK_KILL_FAIL" ] && return 4; [ -n "$MOCK_KILL_ORPHAN" ] && { reap; return 4; }; reap; sleep 0.3; [ -n "$MOCK_CMD_DONE" ] && : > $O/tail.done; return 0; }
    headroom() { echo ${MOCK_HEAD:-200}; }
    tail_end() { log "mock tail_end"; fin 0; }
    if [ "${1:-main}" = main ]; then main $MOCK_OUT; else
      T=$O/tools; HT=$O/hats; TL=$O/tail; FIN=$TL/release_ls_h23_D$DF.npz; mkdir -p $HT; cd $HP
      export HP_EXACT_RECIP=1 PYTHONPATH=$SITE
      watch_h13; takeover; fi ) > $O/out.log 2>&1 &
  local p=$! w
  ( sleep ${RUN_TIMEOUT:-240}; kill $p 2>/dev/null; echo "mock: run timed out" >> $O/out.log ) > /dev/null 2>&1 &
  w=$!
  wait $p; local rc=$?
  kill $w 2>/dev/null; wait $w 2>/dev/null
  return $rc
}
started() { sed -n 's/^release_ls \([^ ]*\) .*/\1/p' $O/stub_args.txt 2>/dev/null | tail -1; }

echo "== S1 launch checks (HATS_DRY=1), the real pipeline and the pins"
mk s1; HATS_DRY=1 run main; rc=$?
ok "S1 dry run exits 0 (rc $rc)" $rc
has $O/hats/hats.log "launch: tools and CSV blob-checked"; ok "S1 the real far rows patch the start state and pass the check" $?
has $O/hats/hats.log "chain found, nothing ended"; ok "S1 the chain is walked, nothing ended" $?
alive; ok "S1 the mock tail still runs" $?
[ ! -e $O/hats.took_over ]; ok "S1 no took_over marker" $?
has $O/hats/launch_patch.log "csv patch_vs_hat"; ok "S1 patch_hats printed the old-value check" $?
grep -q 'FAIL' $O/hats/launch_patch.log $O/hats/launch_check.log; [ $? = 1 ]; ok "S1 neither log has a FAIL" $?
reap

echo "== S2 happy path: h13 ends while the script waits; the tail is ended; the restart is from the re-converged hats"
mk s2; trash $O/tail/rls.log
( sleep 3; h13files; ) &
run main; rc=$?
wait
ok "S2 exits 0 through the tail's end (rc $rc)" $rc
has $O/hats/hats.log "h13's end seen"; ok "S2 saw h13's end" $?
has $O/hats/hats.log "patch_hats rc 0, check rc 0"; ok "S2 patch and check passed at the boundary" $?
[ -e $O/hats.took_over ]; ok "S2 the took_over marker exists (the cmd writes tail.done on it)" $?
alive; [ $? = 1 ]; ok "S2 the mock tail is ended" $?
[ "$(started)" = "$O/hats/h13_hat_rc.npz" ]; ok "S2 release_ls started from the re-converged hats state ($(started | sed 's|.*/||'))" $?
grep -q -- "--harm 15,17,19,21,23 --kmax 23 --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads 5 --outer 8 --inner_chord 0 --commit $HC --nk_pc $O/hats/h13_hat_rc_pc.npz" $O/stub_args.txt; ok "S2 the tail's options, unchanged, with --nk_pc the re-converged state's" $?
has $O/hats/hats.log "the tail goes on from the hats"; ok "S2 logged the gate and the start" $?
[ ! -e $O/tail.done ]; ok "S2 the script wrote no tail.done" $?
has $O/run.log "tail job rc 0"; ok "S2 the run ends with 'tail job rc 0'" $?
$PY -I - $O/hats/h13_hat.npz $O/tail/release_ls_h13_D100000.0000.npz <<'PYEOF'
import sys, numpy as np
a, b = np.load(sys.argv[1], allow_pickle=True), np.load(sys.argv[2], allow_pickle=True)
ch = [k for k in b.files if b[k].dtype != object and not np.array_equal(a[k], b[k])]
print("arrays that differ from the h13 state:", ch)
sys.exit(0 if ch else 1)
PYEOF
ok "S2 the hats state differs from the h13 state (a patch was made)" $?
cmp -s $ST $O/tail/release_ls_h13_D100000.0000.npz; ok "S2 the h13 state itself is untouched" $?
reap

echo "== S3 h13 ended not released: no kill"
mk s3; h13files; sed -i.bak 's/"done": true/"done": false/' $O/tail/release_ls.jsonl; trash $O/tail/release_ls.jsonl.bak
run take; rc=$?
ok "S3 exits 0 (rc $rc)" $rc
alive; ok "S3 the tail still runs" $?
[ ! -e $O/hats.took_over ]; ok "S3 no marker" $?
has $O/hats/hats.log "no takeover (rc 2"; ok "S3 logged rc 2" $?
reap

echo "== S4 too late: a record of h15, and (S4b) an h15 step state: no kill"
mk s4; h13files; echo '{"harm": 15, "outer": 0, "F": 1e-20}' >> $O/tail/release_ls.jsonl
run take; rc=$?; ok "S4 exits 0 (rc $rc)" $rc
alive; ok "S4 the tail still runs" $?
has $O/hats/hats.log "no takeover (rc 3"; ok "S4 logged rc 3" $?
reap
mk s4b; h13files; : > $O/tail/release_ls_h15_D100000.0000_step.npz
run take; alive; ok "S4b a step state alone: the tail still runs" $?
has $O/hats/hats.log "no takeover (rc 3"; ok "S4b logged rc 3" $?
reap

echo "== S5 the h13 state's values are not the patch the refit used: no kill"
mk s5; h13files
PYTHONPATH=$SITE $PY $O/tools/patch_hats.py $HP $ST $O/tail/release_ls_h13_D100000.0000.npz $O/hats/refit_d100000.csv --k=15,17 --kind=far > /dev/null 2>&1
run take; rc=$?; ok "S5 exits 0 (rc $rc)" $rc
alive; ok "S5 the tail still runs" $?
has $O/hats/hats.log "the hats state fails"; ok "S5 logged the failed hats state" $?
has $O/hats/patch_hats.log "FAIL: the state's value is not the patch the refit used"; ok "S5 patch_hats names the cause" $?
[ ! -e $O/hats.took_over ]; ok "S5 no marker" $?
reap

echo "== S6 re-converge fails: fall back to the plain restart from the unpatched h13 state"
mk s6; h13files; MOCK_RECONV=fail run take; rc=$?
ok "S6 exits 0 through the tail's end (rc $rc)" $rc
alive; [ $? = 1 ]; ok "S6 the tail was ended" $?
has $O/hats/hats.log "FALLBACK: re-converge rc 1"; ok "S6 logged FALLBACK" $?
[ "$(started)" = "$O/tail/release_ls_h13_D100000.0000.npz" ]; ok "S6 release_ls started from the unpatched h13 state" $?
grep -q -- "--nk_pc $O/tail/release_ls_h13_D100000.0000_pc.npz" $O/stub_args.txt; ok "S6 with the h13 preconditioner" $?
reap

echo "== S7 the gate fails (target |F| 1e-30): the same fallback"
mk s7; h13files; MOCK_F=1e-30 run take
has $O/hats/hats.log "FALLBACK: re-converge rc 0, target |F| '1e-30'"; ok "S7 logged FALLBACK with the number" $?
[ "$(started)" = "$O/tail/release_ls_h13_D100000.0000.npz" ]; ok "S7 started from the unpatched h13 state" $?
reap
mk s7b; h13files; MOCK_F= run take
has $O/hats/hats.log "FALLBACK"; ok "S7b an unreadable |F| also falls back" $?
reap

echo "== S8 corrupt preconditioner, kept corrupt: no kill; (S8b) completed within the retries: takeover"
mk s8; h13files bad; RETRY_S=0.1 run take; rc=$?
ok "S8 exits 0 (rc $rc)" $rc
alive; ok "S8 the tail still runs" $?
has $O/hats/hats.log "no takeover (rc 1"; ok "S8 logged rc 1" $?
reap
mk s8b; h13files bad; ( sleep 2; cp "$W/stub_pc.npz" $O/tail/release_ls_h13_D100000.0000_pc.npz ) &
run take; wait
alive; [ $? = 1 ]; ok "S8b the pc completed during the retries: the tail was ended" $?
[ "$(started)" = "$O/hats/h13_hat_rc.npz" ]; ok "S8b and the restart is from the hats" $?
reap

echo "== S9 the kill does not end the tail: marker moved aside, exit 6, the plain tail goes on"
mk s9; h13files; MOCK_KILL_FAIL=1 run take; rc=$?
ok "S9 exits 6 (rc $rc)" $([ $rc = 6 ]; echo $?)
[ ! -e $O/hats.took_over ] && [ -e $O/hats.took_over.not_ended ]; ok "S9 the marker is moved to took_over.not_ended" $?
alive; ok "S9 the tail still runs" $?
[ -e $O/stub_args.txt ]; [ $? = 1 ]; ok "S9 no second release_ls was started" $?
reap

echo "== S9b the kill ends the python but reports rc 4 (its child, the interpreter, is left): the same, though ps_walk sees no tail"
mk s9b; h13files; MOCK_KILL_ORPHAN=1 run take; rc=$?
ok "S9b exits 6 (rc $rc)" $([ $rc = 6 ]; echo $?)
[ ! -e $O/hats.took_over ] && [ -e $O/hats.took_over.not_ended ]; ok "S9b the marker is moved to took_over.not_ended" $?
[ -e $O/stub_args.txt ]; [ $? = 1 ]; ok "S9b no second release_ls was started" $?
has $O/hats/hats.log "the tail still runs after the kill (rc 4"; ok "S9b logged rc 4" $?
reap
echo "== S9c control: the script without the rc 4 test starts a second tail beside the orphan"
mk s9c; h13files; sed 's/if \[ \$rk = 4 \] || ps_walk/if ps_walk/' "$SCRIPT" > $W/mut9.sh; cmp -s "$SCRIPT" $W/mut9.sh; [ $? = 1 ]; ok "S9c the mutation changed the script" $?
MOCK_KILL_ORPHAN=1 SCRIPT_USED=$W/mut9.sh run take; rc=$?
[ -e $O/stub_args.txt ]; ok "S9c control: without the test a second release_ls IS started (the fault the test catches)" $?
reap

echo "== S10 the kill's cmd.exe wrote tail.done: moved aside before the restart"
mk s10; h13files; MOCK_CMD_DONE=1 run take
[ ! -e $O/tail.done ] && [ -e $O/tail.done.moved_by_hats ]; ok "S10 tail.done is moved aside" $?
reap

echo "== S11 the re-converge hits its cap: the tree is ended and the fallback follows"
mk s11; h13files; MOCK_RECONV=sleep RC_CAP=2 run take
has $O/run.log "hrc: stopped at"; ok "S11 the cap ended the re-converge" $?
has $O/hats/hats.log "FALLBACK"; ok "S11 logged FALLBACK" $?
[ "$(started)" = "$O/tail/release_ls_h13_D100000.0000.npz" ]; ok "S11 started from the unpatched h13 state" $?
reap

echo "== S12 no headroom for the re-converge: the fallback"
mk s12; h13files; MOCK_HEAD=10 run take
has $O/hats/hats.log "FALLBACK: no headroom"; ok "S12 logged FALLBACK: no headroom" $?
[ "$(started)" = "$O/tail/release_ls_h13_D100000.0000.npz" ]; ok "S12 started from the unpatched h13 state" $?
reap

echo "== S13 the plain tail ended before any h13 end: no hats; a finished tail: no hats"
mk s13; trash $O/tail/rls.log; echo "tail job rc 0 00:00:00" >> $O/run.log; run take; rc=$?
ok "S13 exits 0 (rc $rc)" $rc
alive; ok "S13 nothing ended" $?
has $O/hats/hats.log "the tail finished before a h13 end"; ok "S13 logged it" $?
reap
mk s13b; echo x > $O/tail/release_ls_h23_D100000.0000.npz; HATS_DRY=1 run main; rc=$?
ok "S13b a finished tail: exit 0 (rc $rc)" $rc
has $O/hats/hats.log "the tail has finished: no hats"; ok "S13b logged it" $?
reap

echo "== S14 HATS_K other than 15 and 15,17 is refused; a wrong tool blob is refused"
for k in 17 19 15,17,19; do
  mk s14; HATS_K=$k HATS_DRY=1 run main; rc=$?
  [ $rc = 3 ]; ok "S14 HATS_K=$k refused with exit 3 (rc $rc)" $?
  reap
done
mk s14t; sed 's/P_RESID=[0-9a-f]*/P_RESID=0000000000000000000000000000000000000000/' "$SCRIPT" > $W/mut.sh; trash $O/tools
SCRIPT_USED=$W/mut.sh HATS_DRY=1 run main; rc=$?
[ $rc = 3 ]; ok "S14t a wrong tool pin: exit 3 (rc $rc)" $?
has $O/out.log "blob differs"; ok "S14t and the mismatch is named" $?
reap

echo "== S15 the tail end is the old script's, line for line"
sed -n '/^\[ -s \$FIN \] || fin 7$/,/^fin 0$/p' "$OLD" > $W/old_tail_end.txt
sed -n '/^tail_end() {$/,/^}$/p' "$SCRIPT" | sed '1d;$d' > $W/new_tail_end.txt
[ -s $W/old_tail_end.txt ] && cmp -s $W/old_tail_end.txt $W/new_tail_end.txt; ok "S15 $(wc -l < $W/old_tail_end.txt | tr -d ' ') lines equal" $?
cp $W/new_tail_end.txt $W/mutated_tail_end.txt; sed -i.bak 's/fin 10/fin 11/' $W/mutated_tail_end.txt; trash $W/mutated_tail_end.txt.bak
cmp -s $W/old_tail_end.txt $W/mutated_tail_end.txt; [ $? = 1 ]; ok "S15 control: a changed line is caught" $?
echo "== S16 the options of release_ls are the old tail's (the --harm list, --nk_pc and the log apart)"
$PY -I - "$OLD" "$SCRIPT" <<'PYEOF'
import re, sys
def opts(p, key):
    t = open(p).read().replace("\\\n", " ")
    m = re.search(key + r".*?(--harm \S+) (--kmax .*? --commit \S+)", t, re.S)
    return re.sub(r"\s+", " ", m.group(2)), m.group(1)
o, oh = opts(sys.argv[1], r"crun tail 1440000 .*?release_ls \$TS \$O/tail")
n, nh = opts(sys.argv[2], r"crun tail 1440000 .*?release_ls \$START \$TL")
print("old:", oh, o); print("new:", nh, n)
sys.exit(0 if o == n else 1)
PYEOF
ok "S16 --kmax through --commit equal to the old tail's" $?
mk s16; h13files; HATS_RESUME=$O/tail/release_ls_h13_D100000.0000.npz HATS_RESUME_HARM=17,19,21,23 run main; rc=$?
ok "S16 HATS_RESUME restarts without waiting or killing (rc $rc)" $rc
grep -q -- "--harm 17,19,21,23 " $O/stub_args.txt; ok "S16 with the given --harm list" $?
alive; ok "S16 and ends nothing" $?
reap

echo
echo "$NOK ok, $NFAIL FAIL"
[ $NFAIL = 0 ]
