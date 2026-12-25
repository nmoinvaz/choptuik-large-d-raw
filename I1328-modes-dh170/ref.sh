cd ~/Source/out-rtC/shoot; base64 -d ../src13.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u
cd ..; cp shoot/target/quick/rtshoot rtshoot_ref; X=./rtshoot_ref; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
for m in 16 24; do m got/d4_M$m.rts --vectors=bey/v_d4_M$m.bin --refine=2 --out=bey/r_d4_M$m.bin > bey/r_d4_M$m.log 2>&1; cat bey/r_d4_M$m.log; done
m got/d4_M16.rts --box=1.1,2.5,-0.05,0.55
m got/d4_M24.rts --rates=0.17 --mutate=coef
echo "ref done $(date -u)"
