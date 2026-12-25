#!/bin/bash
# walk3.sh BIN NAME TO [D ...]: go on from the states in walk/NAME.txt to TO. Each step is the longest whose starts from the last O states and
# from the last O - 1 differ by less than G; a D of the list that such a step passes is taken instead. A D that fails halves its step, up to 4 times.
cd ~/Source/out-1328d; b=$1 n=$2 end=$3; shift 3; h=walk/$n.txt; O=${O:-16} G=${G:-3e-14}; table=("$@" $end)
Dof() { sed -n 's/^D \([^ ]*\).*/\1/p' $1; }
good() { tail -5 $1 | grep -q '^rc 0' && awk -v c=${C:-1e-11} '/^stage/ {for (i = 1; i < NF; i++) if ($i == "constraint") x = $(i + 1) + 0} END {exit !(x < c)}' $1; }
point() {
    local d=$1 t=${n}_$1
    bin/rtshoot-$b predict st/${t}_p.rts $(tail -n $O $h) --to=$d --by=D^-1/2 || return 1
    ./cut.sh $b ${t}_dd st/${t}_p.rts st/${t}_dd.rts --prec=d --weak=${W:-140} --iter=6 --cut=${S:-1e-3,1e-6,1e-10,1e-14}
    good log/cut_${t}_dd.log || return 1
    ./cut.sh $b ${t}_qd st/${t}_dd.rts st/${t}_qd.rts --prec=q --weak=${V:-66} --iter=${I:-2} --last=1e-26 --cut=${L:-1e-20,1e-26,1e-32,1e-38,1e-44} --dirs=log/dirs_$t.csv
    good log/cut_${t}_qd.log || return 1
    echo st/${t}_qd.rts >> $h
}
ahead() {
    mapfile -t s < $h; local a=$(Dof ${s[-1]}) e d r=
    for e in 1.12 1.1 1.085 1.07 1.06 1.05 1.042 1.035 1.03 1.025 1.02 1.015 1.01 1.006; do
        d=$(awk -v a=$a -v e=$e -v z=$end 'BEGIN {x = int(a * e * 64 + .5) / 64; if (x > z) x = z; printf "%.12g", x}')
        r=$(scratch/pdiff.sh $b $d $O "${s[@]}")
        awk -v r=$r -v g=$G 'BEGIN {exit !(r < g)}' && break
    done
    for e in "${table[@]}"; do awk -v a=$a -v d=$d -v e=$e 'BEGIN {exit !(e > a && e <= d && (e - a) > .4 * (d - a))}' && d=$e; done
    echo "$d $r"
}
while a=$(Dof $(tail -1 $h)); awk -v a=$a -v z=$end 'BEGIN {exit !(a < z)}'; do
    read d r <<< "$(ahead)"; echo "$(date -u '+%F %T') from $a to $d, starts $r apart"; k=0
    until point $d; do
        echo "$(date -u '+%F %T') failed $d"; k=$((k + 1)); [ $k -gt 4 ] && exit 1
        d=$(awk -v a=$a -v b=$d 'BEGIN {printf "%.12g", int(64 * 2 / (1 / a + 1 / b) + .5) / 64}')
    done
    echo "$(date -u '+%F %T') solved $d"
done
