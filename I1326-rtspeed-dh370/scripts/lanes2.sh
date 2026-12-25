cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new4/profiles.txt
r() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" nice -n 10 "$@"; echo "rc $?"; }
X=new4/shoot/target/quick/rtshoot
for k in 4 8 8 4 4 8; do r $X newton out/g128.rts out/l128b_$k.rts --jac=f64 --lanes=$k; done
for k in 8 4; do r $X newton out/g192.rts out/l192b_$k.rts --jac=f64 --lanes=$k; done
echo done
