#!/bin/bash
# sme_ab.sh : t5's m411, run with both walk lanes stopped. Two legs, each two bench_step runs at once at 10 threads (the
# lanes' layout) on W51r's and W52r's states (R4) with the walk's match and stored plan, on the patched build: leg A as
# built (SME's D-products, one seat per process), then leg B with MD_SME_DMAT_USERS=0 (none by SME). Then the bit
# compares, the stderr checks and the timing table (sme_ab_sum.py). A run that fails or times out ends the bench.
# DRY=1 prints the commands.
S=$HOME/Source; W=$S/choptuik-smeab; V=$S/venv-smeab; O=$S/raw-1274/I1295-mm5/sme_ab
X=$S/choptuik-i1295/hp/i1295/bench_step.py
H=$S/raw-1274/I1153-mm5/frontier/h22/R4
Z1=$H/W51r/nh3093125h22wr_D3.009313_M320.npz; Z2=$H/W52r/nh30928125h22wr_D3.009281_M320.npz
stamp() { date -u '+%F %T'; }
if [ -z "$DRY" ] && pgrep -f "lane_[ab][0-9]*.sh|pjo_d.sh|rii.py|bench_step.py" > /dev/null; then
  echo "$(stamp) REFUSED: a walk or bench process runs:"; pgrep -fl "lane_[ab][0-9]*.sh|pjo_d.sh|rii.py|bench_step.py"; exit 2
fi
leg() { # NAME ENV
  name=$1; ev=$2; pids=()
  echo "$(stamp) leg $name start, load $(sysctl -n vm.loadavg)" | tee -a "$O/legs.log"
  for k in 1 2; do
    z=$Z1; [ $k = 2 ] && z=$Z2
    echo "$(stamp) ${name}_$k: cd $W/hp && env $ev nice -n 10 timeout 5400 $V/bin/python $X step $O/${name}_$k $z --threads 10 --match out --plan stored"
    [ -n "$DRY" ] && continue
    ( cd "$W/hp" && env -u HP_FFT_DMAT -u HP_COMPACT_DMAT -u MD_SME_DMAT_USERS $ev /usr/bin/time -l -o "$O/${name}_$k.time" \
        nice -n 10 timeout 5400 "$V/bin/python" "$X" step "$O/${name}_$k" "$z" --threads 10 --match out --plan stored ) \
        > "$O/${name}_$k.log" 2>&1 &
    pids+=($!)
  done
  [ -n "$DRY" ] && return 0
  bad=0
  for k in 1 2; do
    wait "${pids[$((k - 1))]}"; rc=$?
    echo "$(stamp) ${name}_$k rc $rc" | tee -a "$O/legs.log"
    { [ $rc -ne 0 ] || ! grep -q "newton 1:" "$O/${name}_$k.log"; } && bad=1
  done
  echo "$(stamp) leg $name end, load $(sysctl -n vm.loadavg)" | tee -a "$O/legs.log"
  [ $bad -eq 0 ] || { echo "$(stamp) BENCH STOP: leg $name failed or timed out"; exit 1; }
}
leg A HP_UNUSED=1
leg B MD_SME_DMAT_USERS=0
[ -n "$DRY" ] && { echo "DRY: checks not run"; exit 0; }
cd "$W/hp" || exit 3
"$V/bin/python" "$X" compare "$O/A_1" "$O/B_1" > "$O/compare_1.log" 2>&1; r1=$?
"$V/bin/python" "$X" compare "$O/A_2" "$O/B_2" > "$O/compare_2.log" 2>&1; r2=$?
"$V/bin/python" "$X" compare "$O/A_1" "$O/A_2" > "$O/compare_ctl.log" 2>&1; r3=$?
echo "compare W51r A/B rc $r1 (must be 0), W52r A/B rc $r2 (must be 0), control W51r/W52r rc $r3 (must be 1)" | tee "$O/compares.txt"
"$V/bin/python" -I "$O/sme_ab_sum.py" "$O" | tee "$O/summary.txt"
rs=${PIPESTATUS[0]}
[ $r1 -eq 0 ] && [ $r2 -eq 0 ] && [ $r3 -eq 1 ] && [ $rs -eq 0 ] && echo "$(stamp) sme_ab done: checks pass" || { echo "$(stamp) sme_ab done: a check FAILED"; exit 1; }
