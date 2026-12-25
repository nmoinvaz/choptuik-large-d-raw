cd ~/rtc/new/shoot; export CARGO_BUILD_JOBS=3; unset RUSTFLAGS
cargo build --locked > ../../dbg_build.log 2>&1; echo "build rc $?"
cp target/debug/rtshoot ~/rtc/dbg_before
for s in "" 1048576 4194304; do echo "== x86 before, RUST_MIN_STACK '$s'"
if [ -n "$s" ]; then export RUST_MIN_STACK=$s; else unset RUST_MIN_STACK; fi
RAYON_NUM_THREADS=2 ~/rtc/dbg_before modes tests/d4_M32.rts --vectors=tests/d4_M32_growing.bin 2>&1 | tail -n 4 | cut -c1-160; echo "rc ${PIPESTATUS[0]}"; done
echo "dbg finished $(date -u +%T)"
