#!/bin/bash
# the middle sample again, with V's rounding bounded column by column (--errv=weighted, b58842676)
O=$HOME/Source/out-361s2box; DIR=$O/box10002; export PATH=$HOME/.local/bin:/usr/bin:/bin; cd $HOME/Source/choptuik-361s2box/solver/inner_conv || exit 1
P=$HOME/Source/venv-1326n/bin/python; OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
B="0 1/10000 9 $DIR 90 41 27"
git log -1 --format=%h > $O/b3.rc
wait-arriba mem --available-above 14GiB --for 60s --interval 20s --timeout 6h > /dev/null 2>&1 || { echo "s13.nomem 3" >> $O/b3.rc; exit 3; }
OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 nice -n 12 /usr/bin/time -v $P nk_box.py sample $B 13 $OPT > $O/s13w.log 2>&1; echo "s13 rc $? $(date -u +%T)" >> $O/b3.rc
