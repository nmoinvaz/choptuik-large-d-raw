# j7.sh: D 7.3 on 48 and 64 points down to noise 1e-19, from the same prediction
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; mkdir -p t73; L=t73/j7.log; date -u +%T > $L; N=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9
O="--kc=120 --ks=240 --iter=4 --tau_c=1e-9 --pass=1e-8 --tol=1e-8"
./rtq2 regrid n9/pre_7.3.rts t73/pre64.rts --M=64 --nodes=$N > t73/regrid.log 2>&1
t0=$(date +%s); RAYON_NUM_THREADS=4 nice -n 8 ./rtq2 newton n9/pre_7.3.rts t73/48.rts $O --weak=170 --noise=1e-12,1e-16,1e-19 > t73/48.log 2>&1; echo "M 48 rc $? $(($(date +%s)-t0)) s $(tail -1 t73/48.log | cut -c1-400)" >> $L
t0=$(date +%s); RAYON_NUM_THREADS=4 nice -n 8 ./rtq2 newton t73/pre64.rts t73/64.rts $O --weak=230 --noise=1e-12,1e-16,1e-19,1e-21 > t73/64.log 2>&1; echo "M 64 rc $? $(($(date +%s)-t0)) s $(tail -1 t73/64.log | cut -c1-400)" >> $L
echo END >> $L
