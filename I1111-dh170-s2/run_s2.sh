#!/bin/bash
# #1111 stage 2 on dh170: ell_orth.py selftest (+3 mutations) and the root of R0 at k_c 127, D 23.0 (README of this folder).
# Every step is a systemd user unit (systemd-inhibit, nice 10, /usr/bin/time -v, timeout). Steps in steps.txt, tag [s2].
# STOP_s2.txt on a pin, a selftest or a mutation that does not read as written; DONE_s2.txt when the root job and the reader have run.
# Env overrides (tests): OUT WT PY CACHE NODES CAPROOT DRY
OUT=${OUT:-$HOME/Source/choptuik-large-d-raw-p4/I1111-dh170-s2}
WT=${WT:-$HOME/Source/choptuik-1111s2}
PY=${PY:-$HOME/Source/choptuik-large-d-1058b/.venv/bin/python}
CACHE=${CACHE:-$HOME/Source/i1111s2-dh170-cache/c127r0}
NODES=${NODES:-0.019:0.081:11}
CAPROOT=${CAPROOT:-21600}
TAG=s2
WTM=$WT/solver/matter
cd $OUT || exit 1
stamp() { date -u '+%F %T'; }
step() { echo "$(stamp) UTC [$TAG] $*" >> $OUT/steps.txt; }
stop() { step "STOP: $*"; echo "STOP $(stamp) UTC: $*" > $OUT/STOP_$TAG.txt; exit 1; }
blob() { git hash-object --no-filters "$1" | cut -c1-8; }
need() { [ "$(blob $1)" = "$2" ] || stop "blob of $1 is $(blob $1), wanted $2"; }
[ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = 8cdfa90b ] || stop "worktree is not at 8cdfa90b"
need $WTM/ell_orth.py 2003c4e0; need $WTM/ell_b12rs.py a1fff74f; need $WTM/ell_fastm.py 3431e32e; need $WTM/ell_ddm.py 64c4337f
need $WTM/ell_dd.py 7e58fcbc; need $WTM/dss_ell.py 5d28c19e; need $WTM/ddnp.py 9b1fb195; need $WTM/ell_fastdd.py 237ebfdd
need $OUT/in/sol_l1kc127k070w2_D23.0000.npy 90d3e655; need $OUT/in/l1kc127k070w2.jsonl d1a3a641
export PYTHONPATH=$HOME/Source/ellrs-site-1102
$PY -c "import ellrs" 2> $OUT/ellrs_check.err || stop "import ellrs failed ($(tail -1 $OUT/ellrs_check.err))"
step "static pins ok (worktree 8cdfa90b, ell_orth.py 2003c4e0, ell_b12rs.py a1fff74f, ell_fastm.py 3431e32e, ell_ddm.py 64c4337f, ell_dd.py 7e58fcbc, dss_ell.py 5d28c19e, ddnp.py 9b1fb195, ell_fastdd.py 237ebfdd, R0 state 90d3e655, record d1a3a641); import ellrs ok; reader results_s2.py $(blob $OUT/results_s2.py)"
e=""
for m in "" gap interp floor; do
  if [ -z "$m" ]; then $PY -I results_s2.py selftest > selftests/selftest_results_s2.txt 2>&1; else $PY -I results_s2.py selftest --mutate=$m > selftests/selftest_results_s2_$m.txt 2>&1; fi; e="$e $?"
done
step "results_s2.py selftest exits (plain, gap, interp, floor):$e (0 1 1 1 wanted)"
[ "$e" = " 0 1 1 1" ] || stop "a results_s2.py selftest or mutation did not read as written"

unit() {   # unit NAME TIMEOUT LOG CMD...: one systemd-run unit, in the background; logs progress every 15 min; returns the command's exit status
  local name=$1 to=$2 log=$3 pid t=0; shift 3
  systemd-run --user --wait --collect --unit=$name --working-directory=$WTM \
    -p StandardOutput=append:$OUT/$log -p StandardError=append:$OUT/$log \
    -E PYTHONPATH=$PYTHONPATH -E OPENBLAS_NUM_THREADS=1 -E RAYON_NUM_THREADS=4 -E ELL_ORTH_B12_THREADS=4 \
    -E OMP_NUM_THREADS=1 -E MKL_NUM_THREADS=1 -E VECLIB_MAXIMUM_THREADS=1 \
    /usr/bin/systemd-inhibit --what=sleep "--why=#1111 stage 2 $name" --mode=block nice -n 10 /usr/bin/time -v timeout $to "$@" > $OUT/unit_$name.out 2>&1 &
  pid=$!
  while kill -0 $pid 2> /dev/null; do
    sleep 15; t=$((t + 15))
    if [ $((t % 900)) = 0 ] && systemctl --user is-active --quiet $name; then
      step "$name alive $t s: MemoryCurrent $(systemctl --user show $name -p MemoryCurrent --value) B, MemoryPeak $(systemctl --user show $name -p MemoryPeak --value) B, cached block sets $(ls $CACHE 2> /dev/null | wc -l), $(grep -c 'blocks at lam' $OUT/$log) computed lines in the log"
    fi
  done
  wait $pid
}
run_step() {   # run_step NAME TIMEOUT LOG CMD...
  local name=$1 t0=$(date +%s) rc
  step "$name starts (timeout $2 s): ${*:4}"
  unit "$@"; rc=$?
  step "$name exit $rc, $(( $(date +%s) - t0 )) s; $(grep -E 'Maximum resident|Elapsed' $OUT/$3 | tail -2 | tr -s '\t' ' ' | tr '\n' ';')"
  return $rc
}
# ---- 1. selftest and its three controls (each control must exit 1)
run_step i1111s2-st 1800 selftests/ell_orth_selftest.txt $PY -u ell_orth.py selftest; r0=$?
r1=0; r2=0; r3=0
run_step i1111s2-st-keepall 1800 selftests/ell_orth_selftest_keepall.txt $PY -u ell_orth.py selftest --mutate=keepall; r1=$?
run_step i1111s2-st-cutplus 1800 selftests/ell_orth_selftest_cutplus.txt $PY -u ell_orth.py selftest --mutate=cutplus; r2=$?
run_step i1111s2-st-lref 1800 selftests/ell_orth_selftest_lref.txt $PY -u ell_orth.py selftest --mutate=lref; r3=$?
step "ell_orth.py selftest exit $r0 (0 wanted); keepall $r1, cutplus $r2, lref $r3 (1 wanted each)"
[ "$r0 $r1 $r2 $r3" = "0 1 1 1" ] || stop "ell_orth.py selftest or a control did not read as written"
[ -n "$DRY" ] && { step "DRY: root not started"; exit 0; }
# ---- 2. the root of R0
mkdir -p $CACHE
run_step i1111s2-root $CAPROOT r0_orth.log $PY -u ell_orth.py root $OUT/in/l1kc127k070w2.jsonl $OUT/in/sol_l1kc127k070w2_D23.0000.npy 23.0 0.020 0.080 $OUT/r0_orth.jsonl \
  --interp=$NODES --b12=rust --floors=3e-5,1e-5,1e-4,1e-6,0 --lrefs=lo,hi --tol=1e-10 --cache=$CACHE --tag=r0 --pin=90d3e655,d1a3a641; rc=$?
step "ell_orth.py root exit $rc (0 all roots tol, 4 one did not, 3 refused, 124 the cap)"
$PY -I results_s2.py read r0_orth.jsonl r0_orth.log > results_s2.md 2> results_s2.err; rr=$?
step "results_s2.py read exit $rr (0 bars 1-3 met, 2 no records, 3 interpolation or refused, 4 a root at floor 3e-5 not tol, 5 no clean gap), results_s2.md"
echo "$TAG DONE $(stamp) UTC, root exit $rc, reader exit $rr" > DONE_$TAG.txt
step "done"
