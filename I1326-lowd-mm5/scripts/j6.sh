# j6.sh: D 9.1 on to noise levels below the smallest singular value (about 1e-17)
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; L=tc/j6.log; date -u +%T > $L
RAYON_NUM_THREADS=4 nice -n 8 ./rtq2 newton tc/a.rts tc/d.rts --kc=120 --ks=240 --weak=130 --iter=6 --noise=1e-16,1e-19,1e-22 --tau_c=1e-10 --pass=1e-9 --tol=1e-9 > tc/d.log 2>&1
echo "d rc $? $(date -u +%T) $(tail -1 tc/d.log | cut -c1-420)" >> $L; echo END >> $L
