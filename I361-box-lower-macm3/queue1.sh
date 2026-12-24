#!/bin/bash
# one interval at a time: the rest of range 1, the pilot of range 2, then [0, 1/2000] again with this program
O=/Users/nathan/Source/out-361box3
r1() { $O/drive.sh r1_$1 interval "$1" --cut=7 --Jw=130 --L=151 --centre=$O/centre_r1.json.gz --out=$O/box_r1; }
r1 5; r1 4; r1 3
wait-arriba log $O/logs/centre_r2.log -p '^end ' --existing --timeout 40m --full
$O/drive.sh pilot_r2 interval 16 --cut=17 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --probe=12 \
    --centre=$O/centre_r2.json.gz --out=$O/box_r2
r1 2; r1 1; r1 0
for k in 0 1 2 3; do
    probe=""; [ $k = 0 ] && probe="--probe=12"
    $O/drive.sh r0_$k interval $k --cut=4 $probe --centre=/Users/nathan/Source/out-361box2/centre.json.gz --out=$O/box_r0
done
