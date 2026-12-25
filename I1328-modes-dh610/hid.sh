cd ~/Source/out-rtC/hs; X=../code/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
run() { o=$1; f=$2; shift 2; echo "== $o: $f $* $(date -u +%H:%M:%S)"; $X newton $f ../sol/$o.rts "$@"; echo "rc $?"; }
for d in 20 30 40 100; do echo "== resid d${d}_M32"; $X resid d${d}_M32.rts; run d${d}_M32 d${d}_M32.rts; done
for d in 20 40 100; do run d${d}_M32_ks160 d${d}_M32.rts --ks=160; done
echo "== resid d100n_M32"; $X resid d100n_M32.rts; run d100n_M32 d100n_M32.rts; run d100n_M32_ks160 d100n_M32.rts --ks=160
for d in 20 40 100; do run d${d}_M48 d${d}_M48.rts; done
echo "hi done $(date -u)"
