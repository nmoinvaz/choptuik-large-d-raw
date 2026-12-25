#!/bin/bash
# walk.sh BIN NAME "D D ..." STATE... : from the states, solve each D in turn, its start extrapolated in 1/D from the last $O (4) states
# in walk/NAME.txt; no other start. Double-double stages, then quad-double ones. A list of stages that fails is retried once, denser.
cd ~/Source/out-1328d; b=$1 n=$2 ds=$3; shift 3
h=walk/$n.txt; mkdir -p walk; [ -s $h ] || printf '%s\n' "$@" > $h
for d in $ds; do
    s=$(tail -n ${O:-4} $h | tr '\n' ' '); t=${n}_$d
    [ -s st/${t}_qd.rts ] && grep -q "^st/${t}_qd.rts$" $h && continue
    bin/rtshoot-$b predict st/${t}_p.rts $s --to=$d --by=1/D || exit 1
    ./cut.sh $b ${t}_dd st/${t}_p.rts st/${t}_dd.rts --prec=d --weak=${W:-110} --iter=12 --cut=${S:-1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14} ||
        ./cut.sh $b ${t}_dd2 st/${t}_p.rts st/${t}_dd.rts --prec=d --weak=${W:-110} --iter=20 --cut=1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12,1e-13,1e-14 || exit 1
    ./cut.sh $b ${t}_qd st/${t}_dd.rts st/${t}_qd.rts --prec=q --weak=${V:-66} --iter=8 --cut=${L:-1e-17,1e-20,1e-23,1e-26,1e-29} --dirs=log/dirs_$t.csv || exit 1
    echo st/${t}_qd.rts >> $h
done
