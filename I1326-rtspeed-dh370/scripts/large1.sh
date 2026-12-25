cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new/walk96b.txt
N="nice -n 10 new/shoot/target/quick/rtshoot"
t() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB, rc %x" $N "$@"; }
t regrid out/n96-dtn.rts out/g128.rts --M=128
t resid out/g128.rts
t newton out/g128.rts out/s128.rts --jac=f64
t regrid out/n96-dtn.rts out/g192.rts --M=192 --nodes=0.04,0.13,0.25,0.38,0.52,0.66,0.79,0.88,0.93
t resid out/g192.rts
t newton out/g192.rts out/s192.rts --jac=f64
echo done
