# lane19.sh: is the last stage at D 7.9 on 48 points lost by the f64 factors?  The same solve with J factored in double-double
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
t=$(date +%s)
nice -n 8 ./rtl4 newton cone/start_n0.9.rts cone/full.rts --kc=120 --ks=320 --tau_c=1e-9 --tol=1e-8 --pass=1e-4 --weak=130 --iter=5 --noise=1e-12,1e-19,1e-26 > cone/full.log 2>&1
echo "full rc $? $(( $(date +%s) - t )) s | $(tail -1 cone/full.log | cut -c1-330)" >> cone/full_all.log
