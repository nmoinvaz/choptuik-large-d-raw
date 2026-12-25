#!/bin/bash
# after the queue: the two halves of [1/250, 41/10000] (the upper one with the probe), then the controls on the upper
# half; each mutation must exit 1
O=/Users/nathan/Source/out-361low2
cd $O
while ! grep -qE 'all done|^stopped|did not' logs/queue.log; do wait-arriba log --existing --pattern 'all done|^stopped|did not' $O/logs/queue.log --timeout 60m > /dev/null 2>&1; done
grep -q 'all done' logs/queue.log || { echo "queue did not finish"; exit 1; }
run() { n=$1; k=$2; shift 2; ./drive.sh $n interval $k "$@" --cut=2 --J=66 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/4000 --pd=11 --centre=$O/centre_r4.json.gz --out=$O/box_r5; echo "$(date -u '+%H:%M:%S') $n: $(grep '^exit' logs/$n.log)"; }
run j0 0
run j1 1 --probe=12
grep -q '^exit 0' logs/j0.log && grep -q '^exit 0' logs/j1.log || { echo "an interval above 1/250 failed"; exit 1; }
run ctl_e0centre 1 --mutate=e0centre
run ctl_drope 1 --mutate=drope
run ctl_ainv 1 --mutate=ainv
run ctl_noinverse 1 --probe=12 --probe_mutate=noinverse
echo after done
