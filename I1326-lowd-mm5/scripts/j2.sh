# j2.sh: solution 3 on 48 points with the constraint, from the mapped series states
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; mkdir -p j48; L=j48/j2.log; date -u +%T > $L; N=0.07,0.2,0.3,0.4,0.5,0.6,0.8
for D in 9.4 10 10.7 11.4 12 12.5263; do
 I=st/p96_$D.rts; [ $D = 9.4 ] && I=st/k96_9.4_c21.rts
 ./rtq regrid $I j48/s_$D.rts --M=48 --nodes=$N > j48/s_$D.log 2>&1
 RAYON_NUM_THREADS=8 nice -n 8 ./rtq newton j48/s_$D.rts j48/$D.rts --kc=120 --ks=240 --weak=170 --iter=4 --noise=1e-12,1e-16 --tau_c=1e-8 --pass=1e-9 --tol=1e-9 > j48/$D.log 2>&1; echo "$D rc $? $(date -u +%T)" >> $L; tail -1 j48/$D.log | cut -c1-330 >> $L
done
echo END >> $L
