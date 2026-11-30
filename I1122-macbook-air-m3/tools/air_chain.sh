#!/bin/bash
# air_chain.sh: builds A, B, base one at a time, then the same-machine checks of each, then the alternating bench (#1122).
# Stops at the first build that fails its exit code or its import smoke test, and says why in chain.out.
{
R=$HOME/Source/i1122
for V in A B base; do
  bash $R/air_build.sh $V
  if [ "$(cat $R/out_$V/exit.txt 2>/dev/null)" != "exit 0" ]; then
    echo "$(date -u +%T) build $V: $(cat $R/out_$V/exit.txt 2>/dev/null) $(tail -1 $R/out_$V/watch.log 2>/dev/null)" >> $R/chain.out
    [ $V = base ] && BASEFAIL=1 || exit 1
    continue
  fi
  if ! grep -q "imports ok" $R/out_$V/smoke.txt; then echo "$(date -u +%T) build $V smoke failed: $(cat $R/out_$V/smoke.txt)" >> $R/chain.out; exit 1; fi
  echo "$(date -u +%T) build $V ok: $(cat $R/out_$V/site.txt)" >> $R/chain.out
done
[ -n "$BASEFAIL" ] && { echo "$(date -u +%T) base build failed; checks and bench need it: stop" >> $R/chain.out; exit 1; }
for V in base A B; do bash $R/air_check.sh $V > $R/check_$V.out 2>&1; done
echo "$(date -u +%T) checks done" >> $R/chain.out
bash $R/air_bench.sh 3 > $R/bench.out 2>&1
echo "$(date -u +%T) chain done" >> $R/chain.out
exit
}
