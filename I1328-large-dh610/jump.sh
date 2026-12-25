#!/bin/bash
# jump.sh BIN NAME D STATES... : the start at D extrapolated in 1/D from the states, then a double-double solve
cd ~/Source/out-1328d; b=$1 n=$2 d=$3; shift 3
bin/rtshoot-$b predict st/${n}_p.rts "$@" --to=$d --by=1/D && ./cut.sh $b ${n}_dd st/${n}_p.rts st/${n}_dd.rts --prec=d --weak=${W:-110} --iter=12 --cut=${S:-1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-8,1e-9,1e-10,1e-11,1e-12,1e-13,1e-14} --keep=st/${n}_stage.rts --dirs=log/dirs_${n}_dd.csv
