#!/bin/bash
# run_bench.sh : t5's m388 item 3 (2026-12-16 00:42 UTC). Five runs of bench_step.py step on W37's converged state, in the order
# base_1, branch_1, branch_2, base_2, branch_fft, each under timeout 5400 and nice 10, then two compares. A run that fails or hits
# its timeout ends the bench. HP_FFT_DMAT=1 is set for branch_fft's command only. Test overrides: BENCH_R, BENCH_PYBASE,
# BENCH_PYBR, BENCH_Z, DRY=1 (prints the commands).
S=$HOME/Source; RAW=$S/raw-1274
R=${BENCH_R:-$RAW/I1295-mm5/bench}
Z=${BENCH_Z:-$RAW/I1153-mm5/frontier/h22/W37/nh30975h22w_D3.009750_M320.npz}
X=$S/choptuik-i1295/hp/i1295/bench_step.py
WB=$S/choptuik-i1294; WR=$S/choptuik-i1295
PYB=${BENCH_PYBASE:-$S/venv-1294/bin/python}; PYR=${BENCH_PYBR:-$S/venv-1295/bin/python}
P=$(sysctl -n hw.perflevel0.physicalcpu)
echo "P $P" | tee "$R/P.txt"
stamp() { date -u '+%F %T'; }
run() { # NAME WORKTREE PYTHON [ENV=VAL]
  name=$1; wt=$2; py=$3; ev=${4:-HP_UNUSED=1}
  cmd="cd $wt/hp && env $ev $py $X step $R/$name $Z --threads $P"
  echo "$(stamp) $name: $cmd"
  if [ -n "$DRY" ]; then return 0; fi
  echo "start $(stamp)" > "$R/$name.log"
  ( cd "$wt/hp" && env -u HP_FFT_DMAT $ev /usr/bin/time -l -o "$R/$name.time" nice -n 10 timeout 5400 "$py" "$X" step "$R/$name" "$Z" --threads "$P" ) >> "$R/$name.log" 2>&1
  rc=$?
  echo "end $(stamp)" >> "$R/$name.log"; echo "run rc $rc" >> "$R/$name.log"
  echo "$(stamp) $name rc $rc"
  if [ $rc -ne 0 ] || ! grep -q "newton 1:" "$R/$name.log"; then echo "$(stamp) BENCH STOP: $name failed or timed out (rc $rc)"; exit 1; fi
}
run base_1 "$WB" "$PYB"
run branch_1 "$WR" "$PYR"
run branch_2 "$WR" "$PYR"
run base_2 "$WB" "$PYB"
run branch_fft "$WR" "$PYR" HP_FFT_DMAT=1
if [ -n "$DRY" ]; then echo "DRY: compares not run"; exit 0; fi
cd "$WR/hp"
"$PYR" "$X" compare "$R/base_1" "$R/base_2" "$R/branch_1" "$R/branch_2" > "$R/compare_same.log" 2>&1; rc1=$?
echo "compare_same exit $rc1 (must be 0)" | tee -a "$R/compare_same.log"
"$PYR" "$X" compare "$R/base_1" "$R/branch_fft" > "$R/compare_fft.log" 2>&1; rc2=$?
echo "compare_fft exit $rc2 (must be 1)" | tee -a "$R/compare_fft.log"
echo "$(stamp) bench done: compare_same $rc1, compare_fft $rc2"
