# j1.sh: the solve with the constraint, from the mapped series state at D 9.4 and the predictions at D 9.1 and 8.8, M 32
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; mkdir -p j; L=j/j1.log; date -u +%T > $L
O="--kc=120 --ks=240 --weak=120 --iter=4 --noise=1e-12,1e-16,1e-20,1e-24"
one() { T=$1; IN=$2; shift 2; RAYON_NUM_THREADS=6 nice -n 8 ./rtq newton $IN j/$T.rts $O "$@" > j/$T.log 2>&1; echo "$T rc $? $(date -u +%T)" >> $L; tail -1 j/$T.log | cut -c1-330 >> $L; }
one a94 c32_9.4.rts
one a91 u_in/cut_9.1.rts
one a88 u_jump/cut_8.8.rts
one m94 c32_9.4.rts --mutate=joint
echo END >> $L
