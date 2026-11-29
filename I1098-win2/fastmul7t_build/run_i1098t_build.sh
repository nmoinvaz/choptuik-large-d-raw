#!/bin/bash
# #1098 on win2 (the coordinator's hc of 2026-11-29 08:1x UTC, superseding the fat build of fastmul7_build/): the build of hp at d40a9c62 with multidouble's
# [patch.crates-io] rev moved from 09f1118b to 0d9c688f (release/5.1's head: 09f1118 plus the tiling fix, #1119; the code 5.2.0 will contain), in the worktree /d/choptuik-i1098t
# (made by hand, hp/Cargo.toml's one line and hp/Cargo.lock's one line changed by `cargo update -p multidouble`, the diff in cargo_diff.txt).
# Low-memory recipe (CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16: AGENTS.md says the same bits as fat), CARGO_BUILD_JOBS=8, NORMAL priority
# (started through cim_start.ps1 -Normal), cap 21600 s (6 h) on the exact maturin pid (crun). hp/build.sh installs into the venv, which the order forbids, so its steps are run here
# with the install redirected: `maturin build` (RUSTFLAGS -C target-cpu=native, no `nice`, so the class stays Normal) and then pip install --no-deps --target into the NEW site
# folder site_t, for the wheel and for multidouble's Python package at the commit pyproject.toml names (what build.sh's last two steps install). The venv gets nothing:
# multidouble's Python package is uninstalled from it first, and the checks use PYTHONPATH=site_t.
# Then the import report and Cargo.lock report; if hpkernel imports from site_t with isa avx2, step 3 starts by itself (checks_fastmul7t.sh and push_ladder_win.sh side by side).
# usage: run_i1098t_build.sh   (DRY=1: the pins and the plan only)
set -u
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
KC=/d/choptuik-i935-raw/I1025-win2/kc71_leap
. $KC/lib_kcl.sh
OUT=/d/choptuik-i1098-raw-live/I1098-win2/fastmul7t_build; WOUT=D:/choptuik-i1098-raw-live/I1098-win2/fastmul7t_build
T=/d/choptuik-i1098-raw-live/I1098-mac-a/tools/win2
V=/c/Users/nathan/Source/venv-i1098; PY=$V/Scripts/python.exe
SITE=/c/Users/nathan/Source/site_t; SITEW=C:/Users/nathan/Source/site_t
WT=/d/choptuik-i1098t; COMMIT=d40a9c62; CAP=21600
OLDREV=09f1118b1dfa7e40195a44851be14b97ac4dc732; NEWREV=0d9c688f380caf66b8b6e9e11ed861e4c8d4b303
mkdir -p $OUT
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" | tee -a $OUT/build.times; log "i1098t build $*"; }
refuse() { say "STOP: $*"; echo "$*" > $OUT/build_refused.txt; touch $OUT/build.done; exit ${2:-1}; }
bad=0
for p in "setup_wt.sh 419ed9e6" "checks_fastmul7.sh 2b09481a" "push_ladder_win.sh 7a48197b"; do set -- $p; h=$(git hash-object --no-filters $T/$1); case "$h" in $2*) ;; *) say "refuse: $1 is blob $h, not $2"; bad=1;; esac; done
[ -e $OUT/build.done ] && { echo "refuse: build.done exists"; bad=1; }
[ -e $SITE ] && { echo "refuse: $SITE exists (the new site folder must be new)"; bad=1; }
[ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { say "refuse: the worktree $WT is not at $COMMIT"; bad=1; }
[ "$(git -C $WT diff --numstat | tr '\t\n' '  ')" = "1 1 hp/Cargo.lock 1 1 hp/Cargo.toml " ] || { say "refuse: the worktree's changes are not one line each of hp/Cargo.lock and hp/Cargo.toml"; bad=1; }
grep -q "rev = \"$NEWREV\"" $WT/hp/Cargo.toml || { say "refuse: Cargo.toml does not name rev $NEWREV"; bad=1; }
grep -q "rev=$NEWREV#$NEWREV" $WT/hp/Cargo.lock || { say "refuse: Cargo.lock does not name rev $NEWREV"; bad=1; }
[ $bad = 0 ] || exit 2
dfree=$(powershell -NoProfile -Command "[math]::Round((Get-PSDrive D).Free/1GB,1)" | tr -d '\r')
awk -v d="$dfree" 'BEGIN { exit !(d >= 12) }' || refuse "D: has $dfree GB free, below 12 GB"
cg=$(powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem | ForEach-Object { (\$_.TotalVirtualMemorySize - \$_.FreeVirtualMemory) / 1MB }), 1)" | tr -d '\r')
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
say "start: low-memory recipe CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 (the coordinator's order); commit $cg GB, D: $dfree GB free; CARGO_BUILD_JOBS 8, Normal priority, cap $CAP s; rev $OLDREV -> $NEWREV"
[ "${DRY:-0}" = 1 ] && { say "DRY: stops here"; exit 0; }
PIP_NO_CACHE_DIR=1 $PY -m pip uninstall -y multidouble > $OUT/pip_uninstall.log 2>&1
say "multidouble's Python package uninstalled from venv-i1098 first (pip uninstall exit $?; see pip_uninstall.log); the venv's hpkernel: $($PY -c 'import importlib.util as u; print(u.find_spec("hpkernel"))' 2>&1 | tail -1)"
{ echo "rustc $(rustc --version) | cargo $(cargo --version) | maturin $($V/Scripts/maturin.exe --version) | python $($PY --version 2>&1)"; } >> $OUT/build.times
cd $WT/hp || exit 1
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1098 PATH=$V/Scripts:$PATH CARGO_BUILD_JOBS=8 PIP_NO_CACHE_DIR=1
s0=$(date +%s)
RUSTFLAGS="-C target-cpu=native" crun i1098t_build 0 $CAP maturin maturin build --profile release -i $VIRTUAL_ENV/Scripts/python.exe --out $WT/hp/dist > $OUT/build.log 2>&1
rc=$RC; w=$(( $(date +%s) - s0 ))
say "maturin build exit $rc after $w s$([ "$CAPPED" = 1 ] && echo ' (CAPPED, stopped by the exact pid)')"
touch $OUT/build.done
[ $rc = 0 ] || refuse "the build did not exit 0 (exit $rc)" 3
WHL=$(ls $WT/hp/dist/hpkernel-0.1.0-cp314-*.whl 2>/dev/null | head -n 1)
[ -n "$WHL" ] || refuse "no cp314 wheel in $WT/hp/dist" 3
MD=$(sed -n 's/.*"\(multidouble @ [^"]*\)".*/\1/p' $WT/hp/pyproject.toml)
say "installing into the new site folder $SITEW: $(basename $WHL) and $MD"
{ $PY -m pip install --no-deps --target $SITEW $WHL && $PY -m pip install --no-deps --target $SITEW "$MD"; } > $OUT/install.log 2>&1 || refuse "pip install --target into $SITEW failed (install.log)" 3
IM=$(PYTHONPATH=$SITEW $PY -c "import hpkernel, multidouble; print('hpkernel', hpkernel.__file__, hpkernel.isa(), '| multidouble', multidouble.__file__, multidouble.isa())" 2>&1 | tail -1)
say "import (PYTHONPATH=site_t): $IM"
{ for c in multidouble multishoot multisolver; do grep -A2 "name = \"$c\"" $WT/hp/Cargo.lock | tr '\n' ' '; echo; done; } > $OUT/cargo_lock_report.txt
say "Cargo.lock: $(cat $OUT/cargo_lock_report.txt | tr '\n' '|' | cut -c1-500)"
case "$IM" in *"hpkernel "*site_t*avx2*"multidouble "*site_t*) ;; *) refuse "hpkernel and multidouble do not both import from site_t with isa avx2 ($IM)" 4;; esac
say "step 3 starts: checks_fastmul7t.sh (RAW D:/choptuik-large-d-raw-743p, site_t) and push_ladder_win.sh side by side"
( V=$V SITE=$SITEW RAW=D:/choptuik-large-d-raw-743p OUT=$WOUT bash $OUT/checks_fastmul7t.sh > $OUT/checks_driver.out 2>&1 ) &
cq=$!
( PY=$PY bash $T/push_ladder_win.sh 6 $WOUT/checks.done /d/choptuik-i1098-raw-live/I1098-win2/fastmul7t_build:I1098-win2/fastmul7t_build > $OUT/push_driver.out 2>&1 ) &
wait $cq
say "checks_fastmul7t.sh ended (exit_codes.txt): $(tail -n 16 $OUT/exit_codes.txt | tr '\n' ';' | cut -c1-700)"
exit 0
