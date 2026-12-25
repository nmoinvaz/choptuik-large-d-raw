cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
wait-arriba log --pattern "^done" --existing new/solves1.txt
N="nice -n 10 new/shoot/target/quick/rtshoot"
t() { echo "== $* $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"; /usr/bin/time -f "%e s wall, %U s user, rc %x" "$@"; }
for e in dtn dd; do t $N newton states/rt1_D3.05_M64.rts out/m64-$e.rts --ends=$e; done
# nodes nearer the ends, from the solved states
t $N regrid out/rt1_D3.05_M48-f64.rts out/n48.rts --nodes=0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91
t $N resid out/rt1_D3.05_M48-f64.rts
t $N resid out/n48.rts
for k in "80 80" "60 60" "50 50" "40 40"; do set -- $k; t $N newton out/n48.rts out/n48-$1.rts --kc=$1 --ks=$2; done
t $N regrid out/rt1_D3.05_M48-f64.rts out/r96.rts --M=96
t $N regrid out/m64-dd.rts out/n96.rts --M=96 --nodes=0.05,0.15,0.28,0.42,0.56,0.7,0.82,0.91
for e in f64 dtn dd; do t $N newton out/n96.rts out/n96-$e.rts --ends=$e; done
t $N newton out/r96.rts out/r96-dd.rts --ends=dd
echo done
