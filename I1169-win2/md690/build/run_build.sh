#!/bin/bash
# #1169 on win2 (t5's hc of 2026-12-04): the Windows half of hp's multidouble 6.9.0 bit checks (dh370 post 7429242180), step 1, the native build.
# hp at origin/wip/i1169-md690 (757ecf97) in the new worktree D:\choptuik-i1169b, new venv venv-i1169b, fat-LTO release by hp/build.sh
# (RUSTFLAGS target-cpu=native), 6 jobs, BelowNormal, started through start_build.ps1 outside the session. Stop rule (t5): 150 min or
# 36 GB (the largest rustc working set), by the exact pid of the build's own root only: the D 100000 tail and every other process are never touched.
# After a good build: the import and isa, the crate versions of Cargo.lock, and the commit of the installed multidouble package (must be 6462310b: hp/pyproject.toml keeps the 6.8.0 package, dh370's note).
# The bit checks (t5's list, ../checks/) follow the build.
# usage: run_build.sh   (DRY=1: the pins and the plan only)
set -u
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
OUT=/d/choptuik-i1098-raw-live/I1169-win2/md690/build
WT=/d/choptuik-i1169b; COMMIT=757ecf97
V=/c/Users/nathan/Source/venv-i1169b; PY=$V/Scripts/python.exe
CAP=9000; WSCAP=36; NEED=45
mkdir -p $OUT
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" | tee -a $OUT/build.times; }
refuse() { say "STOP: $*"; echo "$*" > $OUT/build_refused.txt; touch $OUT/build.done; exit ${2:-1}; }
[ -e $OUT/build.done ] && { echo "refuse: build.done exists"; exit 2; }
[ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = $COMMIT ] || refuse "the worktree $WT is not at $COMMIT"
[ -z "$(git -C $WT status --short | head -1)" ] || refuse "the worktree is not clean: $(git -C $WT status --short | head -3 | tr '\n' ';')"
[ -x $PY ] || refuse "the venv python is missing ($PY)"
grep -q 'multidouble = "=6.9.0"' $WT/hp/Cargo.toml || refuse "hp/Cargo.toml does not pin multidouble =6.9.0"
grep -q '6462310b5ac4b4ac6e27468b0411a3dba4378297' $WT/hp/pyproject.toml || refuse "hp/pyproject.toml does not name the package commit 6462310b"
cg=$(powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB,1)" | tr -d '\r')
awk -v h="$cg" -v n=$NEED 'BEGIN { exit !(h >= n) }' || refuse "commit headroom $cg GB is under $NEED GB"
say "start: hp at $(git -C $WT rev-parse HEAD), fat LTO release by hp/build.sh, CARGO_BUILD_JOBS 6, BelowNormal, stop rule $CAP s or rustc working set $WSCAP GB, commit headroom $cg GB"
{ echo "rustc $(rustc --version) | cargo $(cargo --version) | maturin $($V/Scripts/maturin.exe --version)"; echo "python $($PY --version 2>&1)"; } >> $OUT/build.times
[ "${DRY:-0}" = 1 ] && { say "DRY: stops here"; exit 0; }
cd $WT || exit 1
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1169b PATH=$V/Scripts:$PATH CARGO_BUILD_JOBS=6 PIP_NO_CACHE_DIR=1
s0=$(date +%s)
bash hp/build.sh > $OUT/build.log 2>&1 &
bp=$!; wp=$(cat /proc/$bp/winpid)
say "build root pid $wp"
CAPPED=""; PEAK=0; PEAKPID=0
while kill -0 $bp 2>/dev/null; do
  el=$(( $(date +%s) - s0 ))
  read rpid rws < <(powershell -NoProfile -File "D:\\choptuik-i1098-raw-live\\I1169-win2\\md690\\build\\ws_rustc.ps1" | tr -d '\r')
  rws=${rws:-0}
  if awk -v a="$rws" -v b="$PEAK" 'BEGIN { exit !(a > b) }'; then PEAK=$rws; PEAKPID=$rpid; fi
  if [ $el -ge $CAP ]; then CAPPED="time $CAP s"; elif awk -v a="$rws" -v b=$WSCAP 'BEGIN { exit !(a >= b) }'; then CAPPED="rustc working set $rws GB (pid $rpid)"; fi
  if [ -n "$CAPPED" ]; then
    cl=$(powershell -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"ProcessId=$wp\").CommandLine" | tr -d '\r')
    case "$cl" in
      *build.sh*) say "stop rule reached ($CAPPED), killing the tree of pid $wp"; MSYS2_ARG_CONV_EXCL='*' taskkill /T /F /PID $wp > /dev/null 2>&1;;
      *) say "stop rule reached ($CAPPED) but pid $wp does not match build.sh (command line: ${cl:0:80}), nothing killed"; CAPPED="$CAPPED, NOT killed";;
    esac
    break
  fi
  sleep 30
done
wait $bp; rc=$?; w=$(( $(date +%s) - s0 ))
say "hp/build.sh exit $rc after $w s$([ -n "$CAPPED" ] && echo " (STOPPED by the rule: $CAPPED)"); the largest rustc working set seen at 30 s sampling: $PEAK GB (pid $PEAKPID)"
touch $OUT/build.done
[ $rc = 0 ] || refuse "the build did not exit 0 (exit $rc)" 3
IM=$($PY -c "import hpkernel, multidouble; print('hpkernel', hpkernel.__file__, hpkernel.isa(), '| multidouble', multidouble.isa())" 2>&1 | tail -1)
say "import: $IM"
{ for c in multidouble multishoot multisolver; do grep -A2 "name = \"$c\"" $WT/hp/Cargo.lock | tr '\n' ' '; echo; done; } > $OUT/cargo_lock_report.txt
{ $PY -m pip show hpkernel multidouble 2>&1 | grep -E '^(Name|Version|Location)'; for d in $V/Lib/site-packages/multidouble-*.dist-info; do echo "$d"; cat "$d/direct_url.json" 2>/dev/null; echo; done; git -C $WT rev-parse HEAD; } > $OUT/versions.txt 2>&1
say "Cargo.lock: $(cat $OUT/cargo_lock_report.txt | tr '\n' '|' | cut -c1-400)"
CID=$(cat $V/Lib/site-packages/multidouble-*.dist-info/direct_url.json 2>/dev/null | $PY -c "import sys, json; print(json.load(sys.stdin)['vcs_info']['commit_id'])" 2>&1 | tail -1)
case "$CID" in 6462310b*) say "package commit: $CID (PASS: 6462310b)";; *) refuse "the installed multidouble package is commit $CID, not 6462310b" 5;; esac
case "$IM" in *"hpkernel "*avx2*) ;; *) refuse "hpkernel does not import with isa avx2 ($IM)" 4;; esac
say "BUILD OK: the bit checks follow"
exit 0
