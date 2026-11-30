#!/bin/bash
# air_chain2.sh: builds B and base one at a time without the load gate (t5, #1122, 2026-11-29: near-clean, load in env.txt),
# then the same-machine checks of base, A and B without the gate (bits do not depend on load), then the alternating bench
# with its gate (idle >= 90% and load < 2 per process, cap 15 min, then it runs and logs the load).
# Stops at the first build that fails its exit code or its import smoke test, and says why in chain.out.
{
R=$HOME/Source/i1122
for V in B base; do
  bash $R/air_build_now.sh $V
  if [ "$(cat $R/out_$V/exit.txt 2>/dev/null)" != "exit 0" ]; then
    echo "$(date -u +%T) build $V: $(cat $R/out_$V/exit.txt 2>/dev/null) $(tail -1 $R/out_$V/watch.log 2>/dev/null)" >> $R/chain.out
    [ $V = base ] && BASEFAIL=1 || exit 1
    continue
  fi
  if ! grep -q "imports ok" $R/out_$V/smoke.txt; then echo "$(date -u +%T) build $V smoke failed: $(cat $R/out_$V/smoke.txt)" >> $R/chain.out; exit 1; fi
  echo "$(date -u +%T) build $V ok: $(cat $R/out_$V/site.txt)" >> $R/chain.out
done
[ -n "$BASEFAIL" ] && { echo "$(date -u +%T) base build failed; checks and bench need it: stop" >> $R/chain.out; exit 1; }
for V in base A B; do bash $R/air_check_now.sh $V > $R/check_$V.out 2>&1; done
echo "$(date -u +%T) checks done" >> $R/chain.out
bash $R/air_bench.sh 3 > $R/bench.out 2>&1
echo "$(date -u +%T) chain done" >> $R/chain.out
exit
}
