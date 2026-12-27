#!/bin/bash
# pol48.sh D M : regrid the polished M 32 state of D to M and polish it, row in polish.csv
cd /home/nathan/Source/out-1331rates
d=$1; m=$2
src=states/q${d}_M32.rts; [ $m = 64 ] && src=states/q${d}_M48.rts
target/quick/rtshoot regrid $src states/g${d}_M$m.rts --M=$m > logs/reg${d}_$m.log 2>&1
TH=${TH:-2} timeout 6000 bash solve_t.sh states/g${d}_M$m.rts states/q${d}_M$m.rts > logs/pol${d}_M$m.log 2>&1
bash polrow.sh states/g${d}_M$m.rts states/q${d}_M$m.rts $d $m
echo "pol48 $d $m done $(date -u +%T)" >> logs/polall.out
