# lane20.sh: solution 4 at D 10 on 48 points from the solve of the series' state, J factored in double-double, stages to 1e-28
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^full' --existing --interval 2s --timeout 1h cone/full_all.log > /dev/null
t=$(date +%s)
nice -n 8 ./rtl4 newton tau/s4_10_b.rts cone/s4full.rts --kc=160 --ks=320 --tau_c=1e-9 --tol=1e-8 --pass=1e-7 --weak=130 --iter=12 --noise=1e-12,1e-19,1e-23,1e-26,1e-28 > cone/s4full.log 2>&1
echo "s4full rc $? $(( $(date +%s) - t )) s | $(tail -1 cone/s4full.log | cut -c1-330)" >> cone/full_all.log
