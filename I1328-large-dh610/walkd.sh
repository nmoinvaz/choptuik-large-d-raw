#!/bin/bash
# walkd.sh BIN NAME "D D ...": as walk2.sh, in double-double alone, the directions below the last cut (S) left out and following the predictor
cd ~/Source/out-1328d; b=$1 n=$2; h=walk/$n.txt
for d in $3; do
    t=${n}_$d
    bin/rtshoot-$b predict st/${t}_p.rts $(tail -n ${O:-14} $h) --to=$d --by=D^-1/2
    ./cut.sh $b ${t}_dd st/${t}_p.rts st/${t}_dd.rts --prec=d --weak=${W:-140} --iter=${I:-6} --cut=${S:-1e-3,1e-8,1e-14} --dirs=log/dirs_$t.csv || exit 1
    echo st/${t}_dd.rts >> $h
done
