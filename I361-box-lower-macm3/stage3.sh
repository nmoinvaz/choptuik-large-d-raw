#!/bin/bash
# the repair of range 3, the cover, the controls
O=/Users/nathan/Source/out-361box3
A=/Users/nathan/Source/out-361box2
A1=(--cut=7 --Jw=130 --L=151 --centre=$O/centre_r1.json.gz --out=$O/box_r1)
A2=(--cut=17 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/1000 --pd=9 --centre=$O/centre_r2b.json.gz --out=$O/box_r2b)
A3=(--cut=4 --J=72 --Jw=160 --L=151 --ratio=11/10 --rdisc=1/2000 --pd=9 --centre=$O/centre_r3b.json.gz --out=$O/box_r3b)
ok() { grep -q '^exit 0' $O/logs/$1.log 2>/dev/null; }
P=$A/centre.json.gz:$O/box_r0:4,$O/centre_r1.json.gz:$O/box_r1:7,$O/centre_r2b.json.gz:$O/box_r2b:17
r3=
$O/drive.sh r3b_3 interval 3 --probe=12 "${A3[@]}"
if ok r3b_3; then
    r3=y
    for k in 0 1 2; do $O/drive.sh r3b_$k interval $k "${A3[@]}"; ok r3b_$k || { echo "range 3 stops at r3b_$k"; r3=; break; }; done
fi
[ -n "$r3" ] && P=$P,$O/centre_r3b.json.gz:$O/box_r3b:4
echo "parts $P" | tee $O/parts.txt
$O/drive.sh cover cover --parts=$P --out=$O/cover
for m in gap join radius; do $O/drive.sh cover_$m cover --parts=$P --out=$O/cover --mutate=$m; done
ctl() {    # name k args...
    local n=$1 k=$2; shift 2
    for m in e0centre drope ainv; do $O/drive.sh ctl_${n}_$m interval $k --mutate=$m "$@"; done
    $O/drive.sh ctl_${n}_noinverse interval $k --probe=12 --probe_mutate=noinverse "$@"
}
[ -n "$r3" ] && ctl r3 3 "${A3[@]}"
ctl r2 16 "${A2[@]}"
ctl r1 6 "${A1[@]}"
echo "stage3 done $(date -u '+%Y-%m-%d %H:%M:%S')"
