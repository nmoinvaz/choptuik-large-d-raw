#!/bin/bash
# air_status.sh: one-shot status of the Air's #1122 chain (no glob that can fail to match)
cd $HOME/Source/i1122 || exit 1
cat chain.out 2>/dev/null
for v in A B base; do
  [ -f out_$v/watch.log ] && sed "s|^|$v watch: |" out_$v/watch.log
  [ -f out_$v/env.txt ] && grep -E '^(start|waited)' out_$v/env.txt | sed "s|^|$v env: |"
  [ -f out_$v/check.log ] && sed "s|^|$v check: |" out_$v/check.log
done
[ -f out_bench/bench.log ] && sed 's|^|bench: |' out_bench/bench.log
echo "status: load $(sysctl -n vm.loadavg) pressure $(sysctl -n kern.memorystatus_vm_pressure_level) swap $(sysctl -n vm.swapusage | cut -c1-60)"
