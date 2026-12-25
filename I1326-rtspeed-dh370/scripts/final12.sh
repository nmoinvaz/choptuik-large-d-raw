cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new5/lanes2.txt
X=new5/shoot/target/quick/rtshoot
r() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, %M kB" timeout 900 nice -n 10 "$@"; echo "rc $?"; }
{
r $X resid states/low/M128_D3.002.rts
r $X regrid states/low/M128_D3.002.rts out/j192.rts --M=192
r $X newton out/j192.rts out/j192s.rts --jac=f64
echo done
} > new5/low192.txt 2>&1
