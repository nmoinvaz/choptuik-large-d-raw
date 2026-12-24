#!/bin/bash
# after queue1 and the degree-13 centre: range 2, hardest interval first, stopping at the first that fails;
# then the controls on the hardest interval of ranges 1 and 2
O=/Users/nathan/Source/out-361box3
wait-arriba pid 40490 --timeout 3h
wait-arriba log $O/logs/centre_r2b.log -p '^end ' --existing --timeout 3h --full
A1=(--cut=7 --Jw=130 --L=151 --centre=$O/centre_r1.json.gz --out=$O/box_r1)
A2=(--cut=17 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --centre=$O/centre_r2b.json.gz --out=$O/box_r2b)
ok() { grep -q '^exit 0' $O/logs/$1.log; }
$O/drive.sh r2_16 interval 16 --probe=12 "${A2[@]}"; ok r2_16 || exit 1
for k in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do $O/drive.sh r2_$k interval $k "${A2[@]}"; ok r2_$k || exit 1; done
$O/drive.sh r1_6_probe interval 6 --probe=12 "${A1[@]}"
for m in e0centre drope ainv; do
    $O/drive.sh ctl_r1_$m interval 6 --mutate=$m "${A1[@]}"
    $O/drive.sh ctl_r2_$m interval 16 --mutate=$m "${A2[@]}"
done
$O/drive.sh ctl_r1_noinverse interval 6 --probe=12 --probe_mutate=noinverse "${A1[@]}"
$O/drive.sh ctl_r2_noinverse interval 16 --probe=12 --probe_mutate=noinverse "${A2[@]}"
echo "queue2 done $(date -u '+%Y-%m-%d %H:%M:%S')"
