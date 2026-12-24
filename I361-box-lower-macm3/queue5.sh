#!/bin/bash
# finishes ranges 0 and 1 after the run that stage2.sh left going, then stage3.sh
O=/Users/nathan/Source/out-361box3
A=/Users/nathan/Source/out-361box2
A0=(--cut=4 --centre=$A/centre.json.gz --out=$O/box_r0)
A1=(--cut=7 --Jw=130 --L=151 --centre=$O/centre_r1.json.gz --out=$O/box_r1)
ok() { grep -q '^exit 0' $O/logs/$1.log 2>/dev/null; }
wait-arriba log $O/logs/r0_3.log -p "^end " --existing --timeout 20m  # the run stage2.sh left going
for k in 0 1 2 3; do ok r0_$k || $O/drive.sh r0_$k interval $k "${A0[@]}"; done
for k in 0 1 2 3 4 5; do ok r1_$k || $O/drive.sh r1_$k interval $k "${A1[@]}"; done
ok r1_6 || $O/drive.sh r1_6 interval 6 --probe=12 "${A1[@]}"
echo "ranges 0 and 1 done $(date -u '+%Y-%m-%d %H:%M:%S')"
exec $O/stage3.sh
