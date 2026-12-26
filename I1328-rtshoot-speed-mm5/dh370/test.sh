#!/bin/bash
export PATH=$HOME/.cargo/bin:$PATH CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-crates/bits/target
cd ~/Source/out-crates/bits/shoot || exit 1; date -u
nice -n 10 cargo test --features few-sizes --bins point_by_point -- --nocapture; echo "rc $?"; date -u; echo "all done"
