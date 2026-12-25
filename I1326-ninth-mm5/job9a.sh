source ~/Source/out-1326n9/env.sh; export VECLIB_MAXIMUM_THREADS=2 OPENBLAS_NUM_THREADS=2 PYTHONPATH=$C
S=$O/scripts; W=$O/d74; mkdir -p $W; cd $W
date -u; nice -n 10 $P $S/prep.py 17 130 b $(for k in 4 5 6 7; do echo $k=$R/bl74_$k.npz; done) 8=$R/table/i8_D74_17_130.npz
date -u; nice -n 10 $P -u $R/../scripts/lmrow.py --law='1/(n+1)' --n=9 --W=10:8,0.1:8,0.01:8,0.001:8 --held-only --out=lr9a.npz 4=b4.npz 5=b5.npz 6=b6.npz 7=b7.npz 8=b8.npz
date -u; nice -n 10 $P -u $R/../scripts/lmfree.py lr9a.npz 17:130 --out=lf9a.npz
date -u; nice -n 10 $P -u $R/../scripts/lmfree.py lf9a.npz 17:130 --it=60 --out=a9a.npz
date -u; nice -n 10 $P -u $C/weak2.py solve a9a.npz --out=w9a.npz; echo rc=$?; date -u; echo DONE
