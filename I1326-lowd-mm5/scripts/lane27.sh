# lane27.sh: solution 4 at D 10 from quad/off.rts (Delta +1.03e-5 off): the smallest singular value in double-double, then the last stage in quad-double with exact factors
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
O="--kc=160 --ks=320 --tau_c=1e-9 --weak=130 --prior=1e-4 --tol=1e-8"
nice -n 8 ./rtl4 newton quad/off.rts quad/x.rts $O --noise=1 --iter=1 > quad/dd1.log 2>&1
echo "dd sigma $(date -u +%T) | $(grep jacobian quad/dd1.log | cut -c1-200)" >> quad/all.log
nice -n 8 ./rtl4 newton quad/off.rts quad/q.rts $O --prec=q --kt=60 --plan_tol=1e-42 --noise=1e-36 --iter=10 > quad/q.log 2>&1
echo "q rc $? $(date -u +%T) | $(tail -1 quad/q.log | cut -c1-330)" >> quad/all.log
