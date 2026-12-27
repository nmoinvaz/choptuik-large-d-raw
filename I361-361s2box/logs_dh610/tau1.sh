#!/bin/bash
# tau of samples 13 and 0 again with more weights, and the script's two controls
O=$HOME/Source/out-361s2box; T=$O/tau; mkdir -p $T/box $T/ctl; cd $O/join/inner_conv; P=$HOME/Source/venv-1326n/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
one() { n=$1; i=$2; out=$3; shift 3; nice -n 5 /usr/bin/time -v $P -u nk_box_tau.py 0 1/10000 9 $O/box10002 90 41 27 $i $out $OPT "$@" > $T/$n.log 2>&1; echo "$n rc $? $(date -u +%T)" >> $T/tau.rc; }
one t13 13 $T/box & one t0 0 $T/box & one xa 13 $T/ctl --mutate=XA & one power 13 $T/ctl --mutate=power & wait; echo "tau1 end" >> $T/tau.rc
