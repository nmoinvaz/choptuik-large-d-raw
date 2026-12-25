cd ~/rtc/new/shoot; export CARGO_BUILD_JOBS=3; unset RUSTFLAGS
one() { RUST_MIN_STACK=$2 RAYON_NUM_THREADS=2 $1 modes tests/d4_M32.rts --vectors=tests/d4_M32_growing.bin 2>&1 | tail -n 1 | cut -c1-110; echo "$1 stack $2 rc ${PIPESTATUS[0]}"; }
for s in 8388608 16777216 33554432; do one ~/rtc/dbg_before $s; done
cp ~/rtc/main_after.rs src/main.rs; cargo build --locked > ../../dbg_build2.log 2>&1; echo "build rc $?"; cp target/debug/rtshoot ~/rtc/dbg_after
one ~/rtc/dbg_after 1048576
echo "dbg2 finished $(date -u +%T)"
