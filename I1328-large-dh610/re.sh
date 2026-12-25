#!/bin/bash
# re.sh BIN "D=STATE ...": each state solved again in quad-double by BIN, nothing left out above 1e-36, into st/n_D_qd.rts
cd ~/Source/out-1328d
for a in $2; do
    d=${a%%=*} s=${a#*=}
    ./cut.sh $1 n_${d}_qd st/$s.rts st/n_${d}_qd.rts --prec=q --chord=1 --weak=${V:-60} --iter=4 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=${L:-1e-31,1e-36,1e-40} --dirs=log/dirs_n_$d.csv
done
