#!/bin/bash
# walk2.sh BIN NAME "D D ..." : go on from the states in walk/NAME.txt through each D, the start extrapolated in 1/D from the last $O (6).
# A D that fails (not converged, or a constraint above $C) gets the middle point in 1/D before it, up to 4 times.
cd ~/Source/out-1328d; b=$1 n=$2 ds=($3); h=walk/$n.txt
Dof() { sed -n 's/^D \([^ ]*\).*/\1/p' $1; }
good() { tail -5 $1 | grep -q '^rc 0' && awk -v c=${C:-1e-11} '/^stage/ {for (i = 1; i < NF; i++) if ($i == "constraint") x = $(i + 1) + 0} END {exit !(x < c)}' $1; }
point() {
    local d=$1 t=${n}_$1 s=$(tail -n ${O:-6} $h | tr '\n' ' ')
    bin/rtshoot-$b predict st/${t}_p.rts $s --to=$d --by=${Y:-1/D} || return 1
    ./cut.sh $b ${t}_dd st/${t}_p.rts st/${t}_dd.rts --prec=d --weak=${W:-110} --iter=10 --cut=${S:-1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14}
    good log/cut_${t}_dd.log || return 1
    ./cut.sh $b ${t}_qd st/${t}_dd.rts st/${t}_qd.rts --prec=q --weak=${V:-66} --iter=${I:-8} --cut=${L:-1e-17,1e-20,1e-23,1e-26,1e-29,1e-32,1e-35,1e-38} --dirs=log/dirs_$t.csv
    good log/cut_${t}_qd.log || return 1
    echo st/${t}_qd.rts >> $h
}
for to in "${ds[@]}"; do
    d=$to k=0
    while :; do
        if point $d; then
            echo "$(date -u '+%F %T') solved $d"; [ $d = $to ] && break; d=$to
        else
            echo "$(date -u '+%F %T') failed $d"; k=$((k + 1)); [ $k -gt 4 ] && exit 1
            a=$(Dof $(tail -1 $h)); d=$(awk -v a=$a -v b=$d 'BEGIN {printf "%.12g", int(64 * 2 / (1 / a + 1 / b) + .5) / 64}')
        fi
    done
done
