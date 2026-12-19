#!/bin/bash
# bench_1300.sh : #1300 on dh370 (i7-8700), #1301 protocol (bench_prab.sh with this folder and the order M K K M). bench_step.py step (one mixed Newton step, as rii.py --newton) on W37's
# converged state, D 3.00975 at M 320, for each run in the order M K L L K M; 6 threads pinned to one thread of six
# physical cores (CPUs 0-5; 6-11 are their second threads), nice 10, timeout 7200. A run that fails or times out ends the bench. Then every run's
# step is compared with M_1's, bit for bit. Test overrides: BENCH_R, BENCH_ORDER, BENCH_PY, DRY=1.
S=$HOME/Source; D=$S/raw-1300/I1300-dh370/e2e
R=${BENCH_R:-$D/bench}
Z=$S/raw-1301/I1153-mm5/frontier/h22/W37/nh30975h22w_D3.009750_M320.npz
X=$D/scripts/bench_step.py
ORDER=${BENCH_ORDER:-"M_1 K_1 K_2 M_2"}
CPUS=0-5; T=6
stamp() { date -u '+%F %T'; }
mkdir -p "$R"; echo "threads $T cpus $CPUS" > "$R/threads.txt"
if [ -z "$DRY" ]; then
  # load sampler (30 s), ended with the bench
  ( while :; do echo "$(stamp) $(cat /proc/loadavg)"; sleep 30; done ) >> "$R/load.log" 2>&1 &
  SAMP=$!; trap 'kill $SAMP 2>/dev/null' EXIT
fi
for name in $ORDER; do
  arm=${name%_*}; wt=$S/prab-$arm; py=${BENCH_PY:-$S/venv-prab-$arm/bin/python}
  echo "$(stamp) $name: cd $wt/hp && taskset -c $CPUS $py $X step $R/$name $Z --threads $T"
  [ -n "$DRY" ] && continue
  echo "start $(stamp) load $(cat /proc/loadavg)" > "$R/$name.log"
  ( cd "$wt/hp" && env -u HP_FFT_DMAT -u HP_COLS_FORM /usr/bin/time -v -o "$R/$name.time" taskset -c $CPUS nice -n 10 \
      timeout 7200 "$py" "$X" step "$R/$name" "$Z" --threads "$T" ) >> "$R/$name.log" 2>&1
  rc=$?
  echo "end $(stamp) load $(cat /proc/loadavg)" >> "$R/$name.log"; echo "run rc $rc" >> "$R/$name.log"
  echo "$(stamp) $name rc $rc"
  if [ $rc -ne 0 ] || ! grep -q "newton 1:" "$R/$name.log"; then echo "$(stamp) BENCH STOP: $name failed or timed out (rc $rc)"; exit 1; fi
done
[ -n "$DRY" ] && { echo "DRY: compares not run"; exit 0; }
outs=""; for name in $ORDER; do outs="$outs $R/$name"; done
( cd "$S/prab-M/hp" && ${BENCH_PY:-$S/venv-prab-M/bin/python} "$X" compare $outs ) > "$R/compare_all.log" 2>&1
rc=$?
echo "compare_all exit $rc (must be 0)" | tee -a "$R/compare_all.log"
python3 "$D/scripts/decide_prab.py" "$R" > "$R/verdict.txt" 2>&1; echo "decide exit $?" >> "$R/verdict.txt"
echo "$(stamp) bench done: compare_all $rc"; cat "$R/verdict.txt"
