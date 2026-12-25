cd ~/Source/out-rtC/shoot; base64 -d ../src6.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u
cd ..; cp shoot/target/quick/rtshoot rtshoot_st; X=./rtshoot_st; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M16.rts --scan=0.1,1.0,6 --lu=dense
m got/d4_M16.rts --scan=0.1,1.0,6
m got/d4_M24.rts --scan=0.1,1.0,3 --lu=dense
m got/d4_M24.rts --scan=0.1,1.0,3
m got/d4_M16.rts --box=0.2,0.7,-0.05,0.55
m got/d4_M16.rts --box=0.05,1.1,-0.05,0.55
m got/d4_M24.rts --box=0.05,1.1,-0.05,0.55
m s2/s2_d8_M16.rts --box=0.05,1.25,-0.05,0.55
m s2/s2_d8_M24.rts --box=0.05,1.25,-0.05,0.55
m s2/s2_d8_M24.rts --box=0.05,2.0,-0.05,0.55
m s2/s2_d8_M24.rts --box=1.0,2.0,-0.05,0.55
m s2/s2_d8_M32.rts --box=0.05,1.25,-0.05,0.55
m got/d4_M32.rts --rates=0.73,0.17
echo "cnt3 done $(date -u)"
