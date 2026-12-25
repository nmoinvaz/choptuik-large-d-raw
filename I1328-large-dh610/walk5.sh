#!/bin/bash
# walk5.sh BIN NAME "D D ...": as walk4.sh without the double-double solve: the start from the last O states of walk/NAME.txt goes
# straight into quad-double, stages L. A D that fails puts the middle point (in 1/D) before it, up to 3 times.
cd ~/Source/out-1328d; b=$1 n=$2; h=walk/$n.txt; O=${O:-14}
good() { tail -5 $1 | grep -q '^rc 0' && awk -v c=${C:-1e-11} '/^stage/ {for (i = 1; i < NF; i++) if ($i == "constraint") x = $(i + 1) + 0} END {exit !(x < c)}' $1; }
point() {
    local d=$1 t=${n}_$1
    bin/rtshoot-$b predict st/${t}_p.rts $(tail -n $O $h) --to=$d --by=D^-1/2 $Y || return 1
    ./cut.sh $b ${t}_qd st/${t}_p.rts st/${t}_qd.rts --prec=q --chord=${H:-1e-20} --weak=${V:-90} --iter=${I:-4} --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=${L:-1e-10,1e-14,1e-18,1e-22,1e-26,1e-30,1e-34,1e-36,1e-20} $X --dirs=log/dirs_$t.csv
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
