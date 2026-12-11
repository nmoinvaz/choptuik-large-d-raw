#!/bin/bash
# usage: run_K40.sh TAG N DPS ; K = 40 runs of branches 1..4 in both forms, 4 at a time; PIDs of each job in pid_K40_<tag>_*.txt
cd CHECKOUT/solver/harmony/magnetism; source VENV/bin/activate
O=SPRITE_OUT; TAG=$1; N=$2; DPS=$3
i=0
for b in 1 2 3 4; do for f in delta eps; do
  nice -n 10 python3 -I wavemap_hierarchy.py run --form $f --zeros $O/zeros_N400.json --branch $b --K 40 --N $N --dps $DPS --out $O/hier_${TAG}_b${b}_$f.json > $O/hier_${TAG}_b${b}_$f.log 2>&1 &
  echo $! > $O/pid_K40_${TAG}_b${b}_$f.txt
  i=$((i+1)); if [ $((i % 4)) -eq 0 ]; then wait; fi
done; done
wait
echo "done $TAG $(date -u '+%H:%M:%S')" >> $O/K40_status_C.txt
