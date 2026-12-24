#!/bin/bash
# after stage3: what Z is at e = 1/250 with J 60
O=/Users/nathan/Source/out-361box3
wait-arriba log $O/logs/queue5.log -p '^stage3 done' --existing --timeout 4h || exit 1
$O/drive.sh top_J60 interval 9 --cut=10 --J=60 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/2000 --pd=9 --centre=$O/centre_r3.json.gz --out=$O/box_top_J60
echo "stage4 done $(date -u '+%Y-%m-%d %H:%M:%S')"
