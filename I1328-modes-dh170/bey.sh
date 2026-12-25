cd ~/Source/out-rtC/shoot; base64 -d ../src10.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u
cd ..; cp shoot/target/quick/rtshoot rtshoot_bey; X=./rtshoot_bey; export RAYON_NUM_THREADS=3; mkdir -p bey
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M16.rts --beyn=0.65,0.25,0.62,0.42,48,16 --out=bey/s1_d4_M16.bin
m got/d4_M24.rts --beyn=0.65,0.25,0.62,0.42,48,16 --out=bey/s1_d4_M24.bin
m s2/s2_d8_M16.rts --beyn=0.75,0.25,0.72,0.42,60,30 --out=bey/s2_d8_M16.bin
m s2/s2_d8_M24.rts --beyn=0.75,0.25,0.72,0.42,60,30 --out=bey/s2_d8_M24.bin
m s2/s2_d5_M24.rts --beyn=1.05,0.25,1.02,0.42,60,30 --out=bey/s2_d5_M24.bin
m s2/s2_d4p13_M32.rts --beyn=1.25,0.25,1.22,0.42,60,30 --out=bey/s2_d4p13_M32.bin
echo "bey done $(date -u)"
