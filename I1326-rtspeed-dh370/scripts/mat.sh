cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
for i in 1 2; do for m in halves fft dense; do
echo "== $1 $m $i $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
nice -n 10 new/shoot/target/quick/examples/bench out/$1.rts --mat=$m
done; done
echo done
