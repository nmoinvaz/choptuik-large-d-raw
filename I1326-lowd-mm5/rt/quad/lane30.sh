# lane30.sh: solution 4 at D 10 in double-double with exact factors from the state of dh370 whose smallest singular value is 2.5e-19 (Delta +8.6e-7 off), stages to 1e-26
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
nice -n 8 ./rtl7 newton quad/s4_10_dh.rts quad/dh.rts --kc=160 --ks=320 --tau_c=1e-9 --weak=130 --prior=1e-5 --tol=1e-8 --pass=1e-7 --noise=1e-20,1e-21,1e-22,1e-23,1e-24,1e-25,1e-26 --iter=14 > quad/dh.log 2>&1
echo "dh rc $? $(date -u +%T) | $(tail -1 quad/dh.log | cut -c1-330)" >> quad/all.log
