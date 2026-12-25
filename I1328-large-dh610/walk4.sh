#!/bin/bash
# walk4.sh BIN NAME "D D ...": from the states in walk/NAME.txt to each D: start from the last O states, stages in double-double, then in quad-double
# to the last cut of L, what is below it follows the start. A D that fails puts the middle point (in 1/D) before it, up to 3 times.
cd ~/Source/out-1328d; b=$1 n=$2; h=walk/$n.txt; O=${O:-14}
good() { tail -5 $1 | grep -q '^rc 0' && awk -v c=${C:-1e-11} '/^stage/ {for (i = 1; i < NF; i++) if ($i == "constraint") x = $(i + 1) + 0} END {exit !(x < c)}' $1; }
point() {
    local d=$1 t=${n}_$1
    bin/rtshoot-$b predict st/${t}_p.rts $(tail -n $O $h) --to=$d --by=D^-1/2 || return 1
    ./cut.sh $b ${t}_dd st/${t}_p.rts st/${t}_dd.rts --prec=d --weak=${W:-140} --iter=6 --cut=${S:-1e-3,1e-8,1e-14}
    good log/cut_${t}_dd.log || return 1
    ./cut.sh $b ${t}_qd st/${t}_dd.rts st/${t}_qd.rts --prec=q --chord=1 --weak=${V:-60} --iter=${I:-4} --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=${L:-1e-20,1e-26,1e-31,1e-36} --dirs=log/dirs_$t.csv
    good log/cut_${t}_qd.log || return 1
    echo st/${t}_qd.rts >> $h
}
for d in $3; do
    k=0
    until point $d; do
        echo "$(date -u '+%F %T') failed $d"; k=$((k + 1)); [ $k -gt 3 ] && exit 1
        a=$(tail -n 1 $h | sed 's/.*_\([0-9.]*\)_.*/\1/'); m=$(awk -v a=$a -v b=$d 'BEGIN {printf "%.12g", int(64 * 2 / (1 / a + 1 / b) + .5) / 64}')
        point $m && echo "$(date -u '+%F %T') solved $m"
    done
    echo "$(date -u '+%F %T') solved $d"
done
