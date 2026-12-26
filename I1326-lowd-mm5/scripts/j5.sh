# j5.sh: D 9.1 from the same prediction with a tighter tolerance on the constraint
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; mkdir -p tc; L=tc/j5.log; date -u +%T > $L
for x in "a 1e-10 1e-12,1e-16" "b 1e-11 1e-12,1e-16" "c 1e-11 1e-12"; do set -- $x
 RAYON_NUM_THREADS=4 nice -n 8 ./rtq2 newton n9/pre_9.1.rts tc/$1.rts --kc=120 --ks=240 --weak=170 --iter=4 --noise=$3 --tau_c=$2 --pass=1e-9 --tol=1e-9 > tc/$1.log 2>&1
 echo "$1 tau_c $2 noise $3 rc $? $(date -u +%T) $(tail -1 tc/$1.log | cut -c1-420)" >> $L
done; echo END >> $L
