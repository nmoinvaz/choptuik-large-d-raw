#!/bin/bash
# #1116 k_c 127 pilot on macm3 (t5's conditions): after chain1 (k_c 55), start only with >= 17 GB free, memory logged
# every 60 s beside it (log only, nothing is killed for memory), 3 threads, nice 10, 3 h cap for the two runs.
{
set -u
O=~/Source/i1116-work/out/kc127p; mkdir -p $O
# wait for chain1's end marker (written after the k_c 55 series and the re-solves) and for chain1 to be gone; a gap
# between two chain scripts started the first copy of this pilot early (22:32 UTC, stopped after 1 min)
until grep -q "series done" ~/Source/i1116-work/out/kc31r/series.log 2>/dev/null && ! pgrep -f "i1116-work/chain1" > /dev/null; do sleep 60; done
TOT=$(sysctl -n hw.memsize)
freegb() { pct=$(memory_pressure 2>/dev/null | awk -F': ' '/free percentage/ {gsub("%","",$2); print $2}'); echo "$pct $TOT" | awk '{printf "%.1f", $1 / 100 * $2 / 2^30}'; }
memlog() { while [ ! -f $O/done.flag ]; do echo "== $(date -u '+%Y-%m-%d %H:%M:%S') free $(freegb) GB" >> $O/memlog.txt; vm_stat | head -11 >> $O/memlog.txt; sleep 60; done; }
waited=0
while true; do
  f=$(freegb); echo "$(date -u '+%Y-%m-%d %H:%M:%S') free $f GB" >> $O/start_check.log
  if awk -v f="$f" 'BEGIN {exit !(f >= 17)}'; then break; fi
  waited=$((waited + 300)); if [ $waited -ge 14400 ]; then echo "not started: under 17 GB free for 4 h" >> $O/start_check.log; touch $O/done.flag; exit; fi
  sleep 300
done
git -C ~/Source/choptuik-large-d fetch -q origin wip/i1116-coll:refs/remotes/origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 checkout -q --detach origin/wip/i1116-coll
git -C ~/Source/choptuik-i1116 log --oneline -1 > $O/commit.txt
memlog &
cd ~/Source/choptuik-i1116/solver/matter
I=~/Source/i1116-work/in; PY=~/Source/venv-macm3-314/bin/python
export OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3 OMP_NUM_THREADS=3
t0=$(date +%s)
run() {  # tag E cap
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') start $1" >> $O/series.log
  /usr/bin/time -l nice -n 10 perl -e 'alarm shift; exec @ARGV' $3 $PY -u ell_coll.py eig $I/l1kc127k070w2.jsonl $I/sol_l1kc127k070w2_D23.0000.npy 23.0 0.08 \
    --E=$2 --P=12 --uL=0.06 --K=100 --nev=10 --condensed=1 --out=$O/kc127p.jsonl --tag=$1 > $O/$1.log 2>&1
  echo "== $(date -u '+%Y-%m-%d %H:%M:%S') end $1 exit $?" >> $O/series.log
}
run r0_e16p12 16 4500
left=$((10800 - ($(date +%s) - t0))); [ $left -gt 600 ] && run r0_e20p12 20 $left || echo "e20 not started: $left s left of the cap" >> $O/series.log
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') pilot done" >> $O/series.log
touch $O/done.flag
exit
}
