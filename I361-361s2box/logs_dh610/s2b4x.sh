#!/bin/bash
# one more sample beside s2box_b4.sh: the last of its list, with the same command
O=$HOME/Source/out-361s2box; DIR=$O/box10002; export PATH=$HOME/.local/bin:/usr/bin:/bin; cd $HOME/Source/choptuik-361s2skip/solver/inner_conv || exit 1
P=$HOME/Source/venv-1326n/bin/python; OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
L=$O/b4; [ -s $DIR/s27_14.npz ] && exit 0
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 12 /usr/bin/time -v $P -u nk_box.py sample 0 1/10000 9 $DIR 90 41 27 14 $OPT > $L/s14.log 2>&1; echo "s14 rc $? $(date -u +%T)" >> $L/b.rc
