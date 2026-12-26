# lane31.sh: the singular values at quad/dd.rts in double-double (q2.log has them in quad-double), then solution 3 at D 3.1 and 3.067 on 192 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
nice -n 8 ./rtl7 newton quad/dd.rts quad/x.rts --kc=160 --ks=320 --tau_c=1e-9 --weak=130 --prior=1e-4 --tol=1e-8 --noise=1 --iter=1 > quad/dd2.log 2>&1
echo "dd2 $(date -u +%T) $(grep lowest quad/dd2.log)" >> quad/all.log
~/Source/venv-1326t/bin/python rt_low10.py fine rtwalk/s3 3 3.1 3.067 --exe=./rtl6L --threads=4 > fine2.log 2>&1; echo "END rc $?" >> fine2.log
