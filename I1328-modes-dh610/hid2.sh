cd ~/Source/out-rtC/hs2; X=../code/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
run() { o=$1; f=$2; shift 2; echo "== $o: $f $* $(date -u +%H:%M:%S)"; $X newton $f ../sol/$o.rts "$@"; echo "rc $?"; }
for m in 16 24 32; do for d in 20 30 40; do run d${d}n_M$m d${d}n_M$m.rts; done; done
for m in 16 24; do run d100n_M$m d100n_M$m.rts; done
echo "hi2 done $(date -u)"
