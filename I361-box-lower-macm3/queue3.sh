#!/bin/bash
# every record with the final program, one run at a time: range 2, ranges 0 and 1, the cover, the controls
O=/Users/nathan/Source/out-361box3
A=/Users/nathan/Source/out-361box2
A0=(--cut=4 --centre=$A/centre.json.gz --out=$O/box_r0)
A1=(--cut=7 --Jw=130 --L=151 --centre=$O/centre_r1.json.gz --out=$O/box_r1)
A2=(--cut=17 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --centre=$O/centre_r2b.json.gz --out=$O/box_r2b)
ok() { grep -q '^exit 0' $O/logs/$1.log; }
$O/drive.sh r2_16 interval 16 --probe=12 "${A2[@]}"; ok r2_16 || exit 1
for k in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do $O/drive.sh r2_$k interval $k "${A2[@]}"; ok r2_$k || exit 1; done
$O/drive.sh r0_0 interval 0 --probe=12 "${A0[@]}"
for k in 1 2 3; do $O/drive.sh r0_$k interval $k "${A0[@]}"; done
$O/drive.sh r1_6 interval 6 --probe=12 "${A1[@]}"
for k in 0 1 2 3 4 5; do $O/drive.sh r1_$k interval $k "${A1[@]}"; done
P=--parts=$A/centre.json.gz:$O/box_r0:4,$O/centre_r1.json.gz:$O/box_r1:7,$O/centre_r2b.json.gz:$O/box_r2b:17
$O/drive.sh cover cover "$P" --out=$O/cover
for m in gap join radius; do $O/drive.sh cover_$m cover "$P" --out=$O/cover --mutate=$m; done
for m in e0centre drope ainv; do
    $O/drive.sh ctl_r1_$m interval 6 --mutate=$m "${A1[@]}"
    $O/drive.sh ctl_r2_$m interval 16 --mutate=$m "${A2[@]}"
done
$O/drive.sh ctl_r1_noinverse interval 6 --probe=12 --probe_mutate=noinverse "${A1[@]}"
$O/drive.sh ctl_r2_noinverse interval 16 --probe=12 --probe_mutate=noinverse "${A2[@]}"
echo "queue3 done $(date -u '+%Y-%m-%d %H:%M:%S')"
