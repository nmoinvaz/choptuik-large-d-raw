#!/bin/bash
# tau of samples 13 and 0 with the weights 1.24 to 1.31
O=$HOME/Source/out-361s2box; T=$O/tau; mkdir -p $T/box2; cd $O/join/inner_conv; P=$HOME/Source/venv-1326n/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
one() { nice -n 5 /usr/bin/time -v $P -u nk_box_tau.py 0 1/10000 9 $O/box10002 90 41 27 $1 $T/box2 $OPT --weights=1.24:1.31:0.01 > $T/w$1.log 2>&1; echo "w$1 rc $? $(date -u +%T)" >> $T/tau.rc; }
one 13 & one 0 & wait; echo "tau2 end" >> $T/tau.rc
