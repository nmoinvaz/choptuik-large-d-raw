cd ~/Source/out-rtC/st; X=../code/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
run() { o=$1; f=$2; shift 2; echo "== $o: $f $* $(date -u +%H:%M:%S)"; $X newton $f ../sol/$o.rts "$@"; echo "rc $?"; }
for m in coef cone; do run d4_M48_$m d4_M48.rts --mutate=$m; done
run d10_M48 d10_M48.rts; run d10_M48_coef d10_M48.rts --mutate=coef
run d6_M48 d6_M48.rts; run d10_M16 d10_M16.rts; run d10_M24 d10_M24.rts; run d6_M24 d6_M24.rts
run d4_M40 d4_M40.rts
run d4_M48_kt30 d4_M48.rts --kt=30; run d4_M48_kt50 d4_M48.rts --kt=50; run d4_M48_kc60 d4_M48.rts --kc=60; run d4_M48_kc120 d4_M48.rts --kc=120; run d4_M48_ks60 d4_M48.rts --ks=60; run d4_M48_ks120 d4_M48.rts --ks=120
run d4_M48_n16 d4_M48_n16.rts; run d4_M48_n5 d4_M48_n5.rts --kc=120 --ks=120
run d6_M64 d6_M64.rts
echo "== quad"; run q4_M64 ../sol/d4_M64.rts --prec=q
echo "all done $(date -u)"
