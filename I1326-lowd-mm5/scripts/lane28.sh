# lane28.sh: the control: solution 4 at D 10 from quad/off.rts (Delta +1.03e-5 off) in double-double with exact factors, stages down to 1e-28
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
nice -n 8 ./rtl7 newton quad/off.rts quad/dd.rts --kc=160 --ks=320 --tau_c=1e-9 --weak=130 --prior=1e-4 --tol=1e-8 --pass=1e-8 --noise=1e-21,1e-23,1e-25,1e-27,1e-28 --iter=20 > quad/dd.log 2>&1
echo "dd rc $? $(date -u +%T) | $(tail -1 quad/dd.log | cut -c1-330)" >> quad/all.log
