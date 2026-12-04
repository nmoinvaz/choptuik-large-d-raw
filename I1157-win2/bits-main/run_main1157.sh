#!/bin/bash
# #1157 on win2 (t5's hc of 2026-12-03): the Windows bit check of origin/main's hp (multishoot 5.3.2, octo-double mode matrix).
# Step 1: fat-LTO release build by hp/build.sh (RUSTFLAGS target-cpu=native) in the worktree D:\choptuik-main-1157 into the new
# venv venv-main1157, BelowNormal (started through start_main1157.ps1, outside the session), cap on the exact root pid.
# Step 2, if the build exits 0 and hpkernel imports with isa avx2: highm_check ref (T45-win), scaled (T81), jets (anm-mac) and
# jets --mutate=kappa against the stored references, three chains side by side, one BLAS thread each.
# Step 3: exit codes to exit_codes.txt, raw push of I1157-win2 from its own push worktree (push_main1157.sh).
# usage: run_main1157.sh   (DRY=1: the pins and the plan only)
set -u
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
OUT=/d/choptuik-i1098-raw-live/I1157-win2/bits-main
WT=/d/choptuik-main-1157; COMMIT=8cf05770; HPSAME=740b026d
V=/c/Users/nathan/Source/venv-main1157; PY=$V/Scripts/python.exe
RAW=D:/choptuik-large-d-raw-743p
CAP=36000; NEED=45
mkdir -p $OUT
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" | tee -a $OUT/build.times; }
refuse() { say "STOP: $*"; echo "$*" > $OUT/build_refused.txt; touch $OUT/build.done; exit ${2:-1}; }
[ -e $OUT/build.done ] && { echo "refuse: build.done exists"; exit 2; }
[ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = $COMMIT ] || refuse "the worktree $WT is not at $COMMIT"
git -C $WT diff --quiet $HPSAME HEAD -- hp || refuse "hp/ at $COMMIT differs from $HPSAME"
[ -z "$(git -C $WT status --short | head -1)" ] || refuse "the worktree is not clean: $(git -C $WT status --short | head -3 | tr '\n' ';')"
[ -x $PY ] || refuse "the venv python is missing ($PY)"
for p in "T45-win/scratch/t45/diag/ref_new.json cb5525a6" "T81/scaled_main.json ba9d3f40" "anm-mac/jets_inputs/jets_inputs.json 0807f73d"; do
  set -- $p; h=$(git hash-object --no-filters /d/choptuik-large-d-raw-743p/$1)
  case "$h" in $2*) ;; *) refuse "reference $1 is blob $h, not $2";; esac
done
cg=$(powershell -NoProfile -Command "[math]::Round((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB,1)" | tr -d '\r')
awk -v h="$cg" -v n=$NEED 'BEGIN { exit !(h >= n) }' || refuse "commit headroom $cg GB is under $NEED GB"
say "start: hp at $(git -C $WT rev-parse HEAD) (hp/ same as $HPSAME), fat LTO release by hp/build.sh, CARGO_BUILD_JOBS 6, BelowNormal, cap $CAP s, commit headroom $cg GB"
{ echo "rustc $(rustc --version) | cargo $(cargo --version) | maturin $($V/Scripts/maturin.exe --version)"; echo "python $($PY --version 2>&1)"; } >> $OUT/build.times
[ "${DRY:-0}" = 1 ] && { say "DRY: stops here"; exit 0; }
cd $WT || exit 1
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-main1157 PATH=$V/Scripts:$PATH CARGO_BUILD_JOBS=6 PIP_NO_CACHE_DIR=1
s0=$(date +%s)
bash hp/build.sh > $OUT/build.log 2>&1 &
bp=$!; wp=$(cat /proc/$bp/winpid)
say "build root pid $wp"
CAPPED=0
while kill -0 $bp 2>/dev/null; do
  if [ $(( $(date +%s) - s0 )) -ge $CAP ]; then
    cl=$(powershell -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"ProcessId=$wp\").CommandLine" | tr -d '\r')
    case "$cl" in
      *build.sh*) say "cap $CAP s reached, killing the tree of pid $wp"; MSYS2_ARG_CONV_EXCL='*' taskkill /T /F /PID $wp > /dev/null 2>&1; CAPPED=1;;
      *) say "pid $wp does not match build.sh (command line: ${cl:0:80}), nothing killed";;
    esac
    break
  fi
  sleep 15
done
wait $bp; rc=$?; w=$(( $(date +%s) - s0 ))
say "hp/build.sh exit $rc after $w s$([ $CAPPED = 1 ] && echo ' (CAPPED, stopped by the exact pid)')"
touch $OUT/build.done
[ $rc = 0 ] || refuse "the build did not exit 0 (exit $rc)" 3
IM=$($PY -c "import hpkernel, multidouble; print('hpkernel', hpkernel.__file__, hpkernel.isa(), '| multidouble', multidouble.isa())" 2>&1 | tail -1)
say "import: $IM"
{ for c in multidouble multishoot multisolver; do grep -A2 "name = \"$c\"" $WT/hp/Cargo.lock | tr '\n' ' '; echo; done; } > $OUT/cargo_lock_report.txt
{ $PY -m pip show hpkernel multidouble 2>&1 | grep -E '^(Name|Version|Location)'; for d in $V/Lib/site-packages/multidouble-*.dist-info; do echo "$d"; cat "$d/direct_url.json" 2>/dev/null; echo; done; git -C $WT rev-parse HEAD; } > $OUT/versions.txt
say "Cargo.lock: $(cat $OUT/cargo_lock_report.txt | tr '\n' '|' | cut -c1-400)"
case "$IM" in *"hpkernel "*avx2*) ;; *) refuse "hpkernel does not import with isa avx2 ($IM)" 4;; esac
say "checks start (RAW $RAW, one BLAS thread each, three chains)"
cd $WT/hp || exit 1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
E=$OUT/exit_codes.txt
echo "# start $(date -u '+%F %T') UTC, hp $(git -C $WT rev-parse --short=8 HEAD), $($PY -c 'import hpkernel; print(hpkernel.__file__, hpkernel.isa())')" >> $E
run() {  # NAME CAP_S cmd...
  local name=$1 cap=$2; shift 2
  local s=$(date +%s)
  timeout $cap "$@" > $OUT/bits_$name.log 2>&1
  echo "$name exit=$? ($(( $(date +%s) - s )) s)" >> $E
}
J=$RAW/anm-mac/jets_inputs/jets_inputs.json
( run ref 7200 $PY -u highm_check.py ref --compare=$RAW/T45-win/scratch/t45/diag/ref_new.json --Ms=48,64,80 ) &
( run scaled 7200 $PY -u highm_check.py scaled --compare=$RAW/T81/scaled_main.json ) &
( run jets 7200 $PY -u highm_check.py jets --compare=$J; run jets_control 7200 $PY -u highm_check.py jets --compare=$J --mutate=kappa ) &
wait
say "checks ended (exit_codes.txt): $(tail -n 4 $E | tr '\n' ';' | cut -c1-400)"
touch $OUT/checks.done
bash $OUT/push_main1157.sh "I1157-win2: bits-main, build and checks ended" > $OUT/push_driver.out 2>&1
exit 0
