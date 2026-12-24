#!/bin/bash
# range 3 (top interval at J 60, then J 72), ranges 0 and 1 again, the cover, the controls
O=/Users/nathan/Source/out-361box3
A=/Users/nathan/Source/out-361box2
A0=(--cut=4 --centre=$A/centre.json.gz --out=$O/box_r0)
A1=(--cut=7 --Jw=130 --L=151 --centre=$O/centre_r1.json.gz --out=$O/box_r1)
A2=(--cut=17 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --centre=$O/centre_r2b.json.gz --out=$O/box_r2b)
R3=(--cut=5 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --centre=$O/centre_r3.json.gz)
ok() { grep -q '^exit 0' $O/logs/$1.log; }
P=$A/centre.json.gz:$O/box_r0:4,$O/centre_r1.json.gz:$O/box_r1:7,$O/centre_r2b.json.gz:$O/box_r2b:17
r3=
$O/drive.sh r3_4_J60 interval 4 "${R3[@]}" --out=$O/box_r3_J60
if ok r3_4_J60; then
    A3=("${R3[@]}" --out=$O/box_r3_J60); r3=$O/box_r3_J60
else
    A3=("${R3[@]}" --J=72 --out=$O/box_r3)
    $O/drive.sh r3_4 interval 4 --probe=12 "${A3[@]}"; ok r3_4 && r3=$O/box_r3
fi
for k in 0 1 2 3; do
    $O/drive.sh r3_$k interval $k "${A3[@]}"
    ok r3_$k || { echo "range 3 stops at r3_$k"; r3=; break; }
done
for k in 0 1 2 3; do $O/drive.sh r0_$k interval $k "${A0[@]}"; done
for k in 0 1 2 3 4 5; do $O/drive.sh r1_$k interval $k "${A1[@]}"; done
$O/drive.sh r1_6 interval 6 --probe=12 "${A1[@]}"
[ -n "$r3" ] && P=$P,$O/centre_r3.json.gz:$r3:5
echo "parts $P" | tee $O/parts.txt
$O/drive.sh cover cover --parts=$P --out=$O/cover
for m in gap join radius; do $O/drive.sh cover_$m cover --parts=$P --out=$O/cover --mutate=$m; done
ctl() {    # name k args...
    local n=$1 k=$2; shift 2
    for m in e0centre drope ainv; do $O/drive.sh ctl_${n}_$m interval $k --mutate=$m "$@"; done
    $O/drive.sh ctl_${n}_noinverse interval $k --probe=12 --probe_mutate=noinverse "$@"
}
[ -n "$r3" ] && ctl r3 4 "${A3[@]}"
ctl r2 16 "${A2[@]}"
ctl r1 6 "${A1[@]}"
echo "stage2 done $(date -u '+%Y-%m-%d %H:%M:%S')"
