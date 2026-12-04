#!/bin/bash
# #1169 side job (t5's hc of 4 Dec 2026): the Windows half of PR #1174 (kind lu of highm_check.py) and PR #1179 (exact resample). BelowNormal, started by start_side.ps1.
#   chain A (the 6.8.0 build's venv, PR 1174 head 6b48fe90's highm_check.py): lu against lu_md680.json (PASS 31), then --mutate=norefine --Ms=32 (FAIL 16 of 20, exit 1)
#   chain B (a COPY of that venv, venv-i1169-res, with PR 1179 head 63dbe887's driver.py over the installed one): resample_check.py, ref against ref_resample_exact.json (PASS 192),
#           the same with --resample=numpy (FAIL 120 of 192, exit 1)
# One BLAS thread; the scripts' own thread default (2). Every command, its output and its exit code are kept in this folder.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
SD=/d/choptuik-i1098-raw-live/I1169-win2/side
RAW=D:/choptuik-i1169-raw-ref
PYA=/c/Users/nathan/Source/venv-i1169/Scripts/python.exe
PYB=/c/Users/nathan/Source/venv-i1169-res/Scripts/python.exe
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUTF8=1
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" | tee -a $SD/side_steps.log; }
step() { # name, cmd...: run, keep output and exit code
  local name=$1; shift
  say "START $name: $*"
  local t0=$(date +%s)
  "$@" > $SD/$name.log 2>&1
  local rc=$?
  echo $rc > $SD/$name.exit
  say "END   $name exit $rc after $(( $(date +%s) - t0 )) s"
}
{ echo "raw reference tree: $(git -C /d/choptuik-i1169-raw-ref rev-parse --short=9 HEAD)"; sha256sum /d/choptuik-i1169-raw-ref/I1169-dh170/jets_md680/jets_md680.json /d/choptuik-i1169-raw-ref/I1169-dh170/lu/lu_md680.json /d/choptuik-i1169-raw-ref/I1169-dh170/resample/ref_resample_exact.json | cut -c1-16,65-; 
  echo "PR 1174 tree: $(git -C /d/choptuik-i1169-lu rev-parse HEAD)  highm_check.py $(sha256sum /d/choptuik-i1169-lu/hp/highm_check.py | cut -c1-12)";
  echo "PR 1179 tree: $(git -C /d/choptuik-i1169-res rev-parse HEAD)  highm_check.py $(sha256sum /d/choptuik-i1169-res/hp/highm_check.py | cut -c1-12)  resample_check.py $(sha256sum /d/choptuik-i1169-res/hp/resample_check.py | cut -c1-12)";
  echo "driver.py: branch $(sha256sum /d/choptuik-i1169-res/hp/python/hpkernel/driver.py | cut -c1-12), installed in the copy $(sha256sum /c/Users/nathan/Source/venv-i1169-res/Lib/site-packages/hpkernel/driver.py | cut -c1-12), installed in the original venv $(sha256sum /c/Users/nathan/Source/venv-i1169/Lib/site-packages/hpkernel/driver.py | cut -c1-12)";
  $PYA -c "import hpkernel, multidouble; print('venv-i1169:', hpkernel.__file__, hpkernel.isa(), multidouble.isa())";
  $PYB -c "import hpkernel, multidouble; print('venv-i1169-res:', hpkernel.__file__, hpkernel.isa(), multidouble.isa())";
  cat /c/Users/nathan/Source/venv-i1169/Lib/site-packages/multidouble-*.dist-info/direct_url.json | $PYA -c "import sys, json; print('multidouble commit', json.load(sys.stdin)['vcs_info']['commit_id'])"; } > $SD/environment.txt 2>&1
chainA() {
  cd /d/choptuik-i1169-lu/hp || return
  step lu_pass $PYA highm_check.py lu --inputs=$RAW/I1169-dh170/jets_md680/jets_md680.json --compare=$RAW/I1169-dh170/lu/lu_md680.json
  step lu_mutate_norefine $PYA highm_check.py lu --inputs=$RAW/I1169-dh170/jets_md680/jets_md680.json --compare=$RAW/I1169-dh170/lu/lu_md680.json --mutate=norefine --Ms=32
}
chainB() {
  cd /d/choptuik-i1169-res/hp || return
  step resample_check $PYB -I resample_check.py
  step ref_exact $PYB highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --compare=$RAW/I1169-dh170/resample/ref_resample_exact.json
  step ref_numpy $PYB highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --resample=numpy --compare=$RAW/I1169-dh170/resample/ref_resample_exact.json
}
chainA & PA=$!
chainB & PB=$!
say "chains A $PA and B $PB running"
wait $PA $PB
say "side job ended"
touch $SD/side.done
