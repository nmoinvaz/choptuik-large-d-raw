# lane16.sh: does the smallest singular value come from the distance of the last node to the light cone?  Solution 3 at D 7.9, 48 points, last node at 0.9, 0.85 and 0.8
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; mkdir -p cone
B=0.07,0.2,0.3,0.4,0.5,0.6,0.7
for last in 0.8,0.9 0.78,0.85 0.8; do
  n=n${last#*,}; t=$(date +%s)
  nice -n 8 ./rtl4 regrid rtwalk/s3/M48/7.9.rts cone/start_$n.rts --M=48 --nodes=$B,$last > cone/regrid_$n.log 2>&1
  nice -n 8 ./rtl4 newton cone/start_$n.rts cone/$n.rts --kc=120 --ks=320 --tau_c=1e-9 --tol=1e-8 --fast=1 --pass=1e-4 --weak=130 --iter=5 --noise=1e-12,1e-19,1e-26 > cone/$n.log 2>&1
  echo "$n rc $? $(( $(date +%s) - t )) s | $(tail -1 cone/$n.log | cut -c1-330)" >> cone/all.log
done
echo "END $(date -u +%T)" >> cone/all.log
