cd ~/Source/out-rtC/shoot; base64 -d ../src5.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u
cd ..; cp shoot/target/quick/rtshoot rtshoot_count; X=./rtshoot_count; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M16.rts --box=0.2,0.7,-0.05,0.55
m got/d4_M16.rts --box=0.05,1.1,-0.05,0.55
m got/d4_M24.rts --box=0.05,1.1,-0.05,0.55
m s2/s2_d8_M16.rts --scan=0.05,1.25,25
m s2/s2_d8_M16.rts --box=0.05,1.25,-0.05,0.55
m s2/s2_d8_M24.rts --box=0.05,1.25,-0.05,0.55
echo "cnt done $(date -u)"
