#!/bin/bash
# #1169 on win2 (t5's order of 2026-12-04, step 2): dh170's bit-check commands of PR 1173 (issue 1169 comment 7419309192) on win2's build of
# bump/multidouble-6.8 (154aa4ea, worktree D:\choptuik-i1169, venv-i1169). One BLAS thread each, hp kernel threads at the scripts' default
# (2), BelowNormal, started through start_checks.ps1. Four chains run at once:
#   A  ref T45-win + its tampered control, scaled (its scale-wrong control is inside the run) + its tampered control, [extra] ref T81 + control
#   B  jets against the new reference, --mutate=kappa, [extra] jets against the old reference (expected 8 of 28 differ), la_dd_bits + control
#   C  modecount_check --quick, new cache (check 5)        } both wait for the modecount_cx build of this tree
#   D  modecount_check --quick, old cache (expected exit 1) }
# Every step: <name>.log and <name>.exit; steps.log has the clock; exit_codes.txt at the end. Alert-only: nothing is killed by a rule here.
# usage: run_checks.sh   (DRY=1: the plan only)
set -u
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
OUT=/d/choptuik-i1098-raw-live/I1169-win2/checks; OUTW=D:/choptuik-i1098-raw-live/I1169-win2/checks
WT=/d/choptuik-i1169; V=/c/Users/nathan/Source/venv-i1169; PY=$V/Scripts/python.exe
RAW=D:/choptuik-i1169-raw-ref; I=$RAW/I1169-dh170
mkdir -p $OUT
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') $*" | tee -a $OUT/steps.log; }
[ -e $OUT/checks.done ] && { echo "refuse: checks.done exists"; exit 2; }
[ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = 154aa4ea ] || { say "STOP: $WT is not at 154aa4ea"; exit 3; }
[ -z "$(git -C /d/choptuik-i1169-raw-ref status --short | head -1)" ] || { say "STOP: the raw reference worktree is not clean"; exit 3; }
for f in T81/ref_main.json T81/scaled_main.json T45-win/scratch/t45/diag/ref_new.json I609-macm3/states/modecount_state_D30.0688_M64.npz \
         I473-macm3/data/modecount_D30.0688_M64_evals.jsonl anm-mac/jets_inputs/jets_inputs.json I1169-dh170/jets_md680/jets_md680.json \
         I1169-dh170/jets_md680/jets_md680_inputs.npz I1169-dh170/bump/ref_main_tampered.json I1169-dh170/bump/ref_T45win_tampered.json \
         I1169-dh170/bump/scaled_main_tampered.json I1169-dh170/bump/la_dd_bits_6.8.0.txt \
         I1169-dh170/check5_md680/modecount_D30.0688_M64_evals_md680.jsonl; do
  [ -s /d/choptuik-i1169-raw-ref/$f ] || { say "STOP: missing reference file $f"; exit 3; }
done
say "start: hp $(git -C $WT rev-parse HEAD), raw reference worktree $(git -C /d/choptuik-i1169-raw-ref rev-parse --short=9 HEAD), sha256 of the references: $(cd /d/choptuik-i1169-raw-ref && sha256sum T81/ref_main.json T45-win/scratch/t45/diag/ref_new.json T81/scaled_main.json I1169-dh170/jets_md680/jets_md680.json | cut -c1-12 | tr '\n' ' ')"
[ "${DRY:-0}" = 1 ] && { say "DRY: stops here"; exit 0; }
export VIRTUAL_ENV=C:/Users/nathan/Source/venv-i1169 PATH=$V/Scripts:$PATH OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PIP_NO_CACHE_DIR=1 CARGO_BUILD_JOBS=6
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
# the first line of the la_dd_bits reference with its last digit changed (the control's input)
tamper_la() { awk 'NR == 1 { c = substr($0, length($0), 1); d = (c ~ /[0-9]/) ? (c + 1) % 10 : "0"; print substr($0, 1, length($0) - 1) d; next } { print }' "$1"; }
la_run() { ( cd ../solver/proof && $PY -X utf8 la_dd_bits.py ) > $OUT/la_dd_bits_win2.txt; }
la_diff() { diff --strip-trailing-cr $OUT/la_dd_bits_win2.txt "$1"; }
c5() { $PY -I -X utf8 modecount_check.py $RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz --M=64 --threads=1 --quick --regress="$2" --regress_n=4 --out=$OUTW/c5_$1_out.jsonl; }

# modecount_cx for this tree (dh170's command: cargo fetch --locked, then hp/modecount_build.sh), in the background; C and D wait for it
( step cx_build 0 bash -c "cd modecount_cx && cargo fetch --locked && cd .. && bash modecount_build.sh" ) &
CX=$!

chainA() {
  step ref_T45win 0 $PY -X utf8 highm_check.py ref --compare=$RAW/T45-win/scratch/t45/diag/ref_new.json --Ms=48,64,80
  step ref_T45win_control 1 $PY -X utf8 highm_check.py ref --compare=$I/bump/ref_T45win_tampered.json --Ms=48
  step scaled 0 $PY -X utf8 highm_check.py scaled --compare=$RAW/T81/scaled_main.json
  step scaled_control 1 $PY -X utf8 highm_check.py scaled --compare=$I/bump/scaled_main_tampered.json
  step ref_T81 0 $PY -X utf8 highm_check.py ref --compare=$RAW/T81/ref_main.json --Ms=48,64,80
  step ref_T81_control 1 $PY -X utf8 highm_check.py ref --compare=$I/bump/ref_main_tampered.json --Ms=48
}
chainB() {
  step jets 0 $PY -X utf8 highm_check.py jets --compare=$I/jets_md680/jets_md680.json
  step jets_kappa 1 $PY -X utf8 highm_check.py jets --compare=$I/jets_md680/jets_md680.json --mutate=kappa
  step la_dd_bits_run 0 la_run
  step la_dd_bits_diff 0 la_diff /d/choptuik-i1169-raw-ref/I1169-dh170/bump/la_dd_bits_6.8.0.txt
  tamper_la /d/choptuik-i1169-raw-ref/I1169-dh170/bump/la_dd_bits_6.8.0.txt > $OUT/la_dd_bits_6.8.0_first_digit_changed.txt
  step la_dd_bits_control 1 la_diff $OUT/la_dd_bits_6.8.0_first_digit_changed.txt
  step jets_old 1 $PY -X utf8 highm_check.py jets --compare=/d/choptuik-i1169-raw-ref/anm-mac/jets_inputs/jets_inputs.json
}
chainC() { while [ ! -e $OUT/cx_build.exit ]; do sleep 10; done; [ "$(cat $OUT/cx_build.exit 2>/dev/null)" = 0 ] || { say "chain C: cx_build did not exit 0, check 5 not run"; return; }
  step check5_new 0 c5 new $I/check5_md680/modecount_D30.0688_M64_evals_md680.jsonl; }
chainD() { while [ ! -e $OUT/cx_build.exit ]; do sleep 10; done; [ "$(cat $OUT/cx_build.exit 2>/dev/null)" = 0 ] || { say "chain D: cx_build did not exit 0, check 5 (old cache) not run"; return; }
  step check5_old 1 c5 old $RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl; }

chainA & PA=$!
chainB & PB=$!
chainC & PC=$!
chainD & PD=$!
say "chains A $PA B $PB C $PC D $PD running"
wait $PA $PB $PC $PD
wait $CX
{ for f in cx_build ref_T45win ref_T45win_control scaled scaled_control jets jets_kappa la_dd_bits_run la_dd_bits_diff la_dd_bits_control check5_new check5_old ref_T81 ref_T81_control jets_old; do
    echo "$f $(cat $OUT/$f.exit 2>/dev/null || echo not-run)"; done; } > $OUT/exit_codes.txt
say "all chains ended; exit_codes.txt written"
touch $OUT/checks.done
