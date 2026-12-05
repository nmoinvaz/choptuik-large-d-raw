#!/bin/bash
# #1169 on win2 (t5's hc of 2026-12-04/05): the Windows bit checks of hp on multidouble 6.9.0 (dh370's branch wip/i1169-md690, 757ecf97, post 7429242180),
# on win2's native build (worktree D:\choptuik-i1169b, venv-i1169b; ../build/). t5's list, unchanged except for the paths:
#   ref     --compare=I1169-dh370/ref_md690/ref_md690.json --Ms=8,16,32,48,64,80,96,128
#   scaled  --compare=T81/scaled_main.json
#   lu      --inputs=I1169-dh170/jets_md680/jets_md680.json --compare=I1169-dh170/lu/lu_md680.json, and its control --mutate=norefine --Ms=32 (must fail)
#   jets    --compare=I1169-dh170/jets_md680/jets_md680.json, and its control --mutate=kappa (must fail)
# Extra, marked: ref --compare=<ref_md690.json with one M 48 hash changed> --Ms=48 (must fail), the control of ref that t5's list lacks.
# One BLAS thread each, hp's kernel threads at the scripts' default, BelowNormal, started through start_checks.ps1. Four chains at once:
#   A ref, its extra control      B scaled, jets, jets control      C lu      D lu control
# Every step: <name>.log and <name>.exit; steps.log has the clock; exit_codes.txt at the end. Alert-only: nothing is killed by a rule here.
# usage: run_checks.sh   (DRY=1: the plan only)
set -u
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
OUT=/d/choptuik-i1098-raw-live/I1169-win2/md690/checks; BUILD=/d/choptuik-i1098-raw-live/I1169-win2/md690/build
WT=/d/choptuik-i1169b; V=/c/Users/nathan/Source/venv-i1169b; PY=$V/Scripts/python.exe
RAWD=/d/choptuik-i1169-raw-ref; RAW=D:/choptuik-i1169-raw-ref
mkdir -p $OUT
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" | tee -a $OUT/steps.log; }
[ -e $OUT/checks.done ] && { echo "refuse: checks.done exists"; exit 2; }
grep -q "BUILD OK" $BUILD/build.times || { say "STOP: the build is not marked BUILD OK"; exit 3; }
[ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = 757ecf97 ] || { say "STOP: $WT is not at 757ecf97"; exit 3; }
[ -z "$(git -C $RAWD status --short | head -1)" ] || { say "STOP: the raw reference worktree is not clean"; exit 3; }
for f in I1169-dh370/ref_md690/ref_md690.json T81/scaled_main.json I1169-dh170/jets_md680/jets_md680.json I1169-dh170/jets_md680/jets_md680_inputs.npz \
         I1169-dh170/lu/lu_md680.json; do
  [ -s $RAWD/$f ] || { say "STOP: missing reference file $f"; exit 3; }
done
HK=$($PY -c "import hpkernel, multidouble; print('hpkernel', hpkernel.__file__, hpkernel.isa(), '| multidouble', multidouble.__file__, multidouble.isa())" 2>&1 | tail -1)
say "hpkernel: $HK"
say "start: hp $(git -C $WT rev-parse HEAD), raw reference worktree $(git -C $RAWD rev-parse --short=9 HEAD), sha256 of the references: $(cd $RAWD && sha256sum I1169-dh370/ref_md690/ref_md690.json T81/scaled_main.json I1169-dh170/jets_md680/jets_md680.json I1169-dh170/lu/lu_md680.json | cut -c1-16 | tr '\n' ' ')"
# the control's input: ref_md690.json with the last hex digit of M 48's residual_hi hash changed
$PY -X utf8 - $RAWD/I1169-dh370/ref_md690/ref_md690.json $OUT/ref_md690_M48_tampered.json <<'PYEOF'
import json, sys
d = json.load(open(sys.argv[1]))
h = d["48"]["residual_hi"]
d["48"]["residual_hi"] = h[:-1] + ("0" if h[-1] != "0" else "1")
json.dump(d, open(sys.argv[2], "w"))
PYEOF
[ "${DRY:-0}" = 1 ] && { say "DRY: stops here"; exit 0; }
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1169b PATH=$V/Scripts:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PIP_NO_CACHE_DIR=1
cd $WT/hp || exit 1

# step NAME EXPECTED_EXIT cmd...   (runs in $WT/hp; output to NAME.log, exit code to NAME.exit)
step() {
  local name=$1 expect=$2; shift 2
  local t0=$(date +%s)
  echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') START $name (expect exit $expect): $*" >> $OUT/steps.log
  "$@" > $OUT/$name.log 2>&1
  local rc=$?
  echo $rc > $OUT/$name.exit
  echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') END   $name exit $rc expect $expect $([ $rc = $expect ] && echo as-expected || echo UNEXPECTED) after $(( $(date +%s) - t0 )) s" >> $OUT/steps.log
}
J=$RAW/I1169-dh170/jets_md680/jets_md680.json
chainA() {
  step ref 0 $PY -X utf8 highm_check.py ref --compare=$RAW/I1169-dh370/ref_md690/ref_md690.json --Ms=8,16,32,48,64,80,96,128
  step ref_control 1 $PY -X utf8 highm_check.py ref --compare=D:/choptuik-i1098-raw-live/I1169-win2/md690/checks/ref_md690_M48_tampered.json --Ms=48
}
chainB() {
  step scaled 0 $PY -X utf8 highm_check.py scaled --compare=$RAW/T81/scaled_main.json
  step jets 0 $PY -X utf8 highm_check.py jets --compare=$J
  step jets_kappa 1 $PY -X utf8 highm_check.py jets --compare=$J --mutate=kappa
}
chainC() { step lu 0 $PY -X utf8 highm_check.py lu --inputs=$J --compare=$RAW/I1169-dh170/lu/lu_md680.json; }
chainD() { step lu_norefine 1 $PY -X utf8 highm_check.py lu --inputs=$J --compare=$RAW/I1169-dh170/lu/lu_md680.json --mutate=norefine --Ms=32; }

chainA & PA=$!
chainB & PB=$!
chainC & PC=$!
chainD & PD=$!
say "chains A $PA B $PB C $PC D $PD running"
wait $PA $PB $PC $PD
{ for f in ref ref_control scaled jets jets_kappa lu lu_norefine; do echo "$f $(cat $OUT/$f.exit 2>/dev/null || echo not-run)"; done; } > $OUT/exit_codes.txt
say "all chains ended; exit_codes.txt written"
touch $OUT/checks.done
