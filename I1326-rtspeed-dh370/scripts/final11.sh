cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new5/low192.txt
X=new5/shoot/target/quick/rtshoot
r() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" timeout 600 nice -n 10 "$@"; echo "rc $?"; }
{
F=states/low/false_D3.43.rts
r $X newton $F out/f64.rts --jac=f64
for m in 96 128; do r $X regrid $F out/fr$m.rts --M=$m; r $X newton out/fr$m.rts out/fs$m.rts --jac=f64; done
echo done
} > new5/false.txt 2>&1
