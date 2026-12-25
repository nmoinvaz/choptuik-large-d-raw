#!/bin/bash
# the controls on interval 15, [99/25000, 1/250], after the queue; each mutation must exit 1, the clean probe 0
O=/Users/nathan/Source/out-361low2
cd $O
while ! grep -qE 'all done|stopped|did not' logs/queue.log; do wait-arriba log --existing --pattern 'all done|stopped|did not' $O/logs/queue.log --timeout 60m > /dev/null 2>&1; done
grep -q 'all done' logs/queue.log || { echo "queue did not finish"; exit 1; }
run() { n=$1; shift; ./drive.sh $n interval 15 "$@" --cut=16 --J=66 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/4000 --pd=11 --centre=$O/centre_r3.json.gz --out=$O/box_r4; echo "$(date -u '+%H:%M:%S') $n: $(tail -1 logs/$n.log | head -c 0)$(grep '^exit' logs/$n.log)"; }
run ctl_e0centre --mutate=e0centre
run ctl_drope --mutate=drope
run ctl_ainv --mutate=ainv
run ctl_noinverse --probe=12 --probe_mutate=noinverse
run probe_clean --probe=12
echo controls done
