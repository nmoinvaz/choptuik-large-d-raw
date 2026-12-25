cd ~/Source/out-rtC/shoot; base64 -d ../src8.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u
cd ..; cp shoot/target/quick/rtshoot rtshoot_st; X=./rtshoot_st; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M16.rts --scan=0.1,1.0,6 --lu=dense
m got/d4_M16.rts --scan=0.1,1.0,6 --time=1
m got/d4_M16.rts --scan=0.1,1.0,6 --time=1 --poly=16 --span=0.05,1.25
m got/d4_M16.rts --poly=6 --span=0.05,1.25
P="--poly=20 --span=0.05,1.45"
m got/d4_M16.rts $P --box=0.2,0.7,-0.05,0.55
m got/d4_M24.rts $P --box=0.05,1.4,-0.05,0.55 --rates=0.73,0.17
m s2/s2_d8_M16.rts $P --scan=0.05,1.45,57 --box=0.05,1.4,-0.05,0.55
m s2/s2_d8_M24.rts $P --scan=0.05,1.45,57 --box=0.05,1.4,-0.05,0.55 --rates=0.1385,0.375,0.575,0.875
m s2/s2_d8_M32.rts $P --box=0.05,1.4,-0.05,0.55 --rates=0.1385,0.375,0.575,0.875
echo "cnt4 done $(date -u)"
