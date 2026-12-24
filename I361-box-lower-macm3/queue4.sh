#!/bin/bash
# range 2 with the final program, then whatever stage2.sh holds (written while range 2 runs)
O=/Users/nathan/Source/out-361box3
A2=(--cut=17 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --centre=$O/centre_r2b.json.gz --out=$O/box_r2b)
ok() { grep -q '^exit 0' $O/logs/$1.log; }
$O/drive.sh r2_16 interval 16 --probe=12 "${A2[@]}"; ok r2_16 || { echo "stopped at r2_16"; exit 1; }
for k in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do $O/drive.sh r2_$k interval $k "${A2[@]}"; ok r2_$k || { echo "stopped at r2_$k"; exit 1; }; done
echo "range 2 done $(date -u '+%Y-%m-%d %H:%M:%S')"
[ -x $O/stage2.sh ] && exec $O/stage2.sh
echo "no stage2.sh"
