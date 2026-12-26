# j3.sh: does a node nearer the light cone cure the start at D 9.1?  The six states on finer nodes, solved again, then the prediction's residual
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; mkdir -p n9; L=n9/j3.log; date -u +%T > $L
N=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9
O="--kc=120 --ks=240 --weak=170 --iter=4 --noise=1e-12,1e-16 --tau_c=1e-8 --pass=1e-9 --tol=1e-9"
for D in 9.4 10 10.7 11.4 12 12.5263; do
 ./rtq regrid w48/$D.rts n9/s_$D.rts --M=48 --nodes=$N > n9/s_$D.log 2>&1 || echo "regrid $D failed" >> $L
 RAYON_NUM_THREADS=4 nice -n 8 ./rtq newton n9/s_$D.rts n9/$D.rts $O > n9/$D.log 2>&1; echo "$D rc $? $(date -u +%T) $(tail -1 n9/$D.log | grep -o 'Delta [0-9.]* M.*' | cut -c1-200)" >> $L
done
echo END >> $L
