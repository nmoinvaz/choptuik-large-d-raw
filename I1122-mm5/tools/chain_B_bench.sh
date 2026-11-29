#!/bin/bash
# chain_B_bench.sh ROUNDS: wait for B's build, then B's hashes, then the alternating runtime bench (#1122).
# The bench starts only when no hash_s.py of mine is running, so its timings do not compete with them.
{
R=$HOME/Source/i1122
while [ ! -f $R/out_B/exit.txt ]; do sleep 30; done
if [ "$(cat $R/out_B/exit.txt)" != "exit 0" ]; then echo "B build failed: $(cat $R/out_B/exit.txt)" > $R/chain.out; exit 1; fi
bash $R/hash_all.sh B > $R/hash_B.out 2>&1
while pgrep -f "hash_s.py" > /dev/null; do sleep 30; done
bash $R/bench_all.sh ${1:-2} > $R/bench_all.out 2>&1
echo "chain done $(date -u +%T)" > $R/chain.out
exit
}
