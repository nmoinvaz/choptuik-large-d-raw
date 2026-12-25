#!/bin/bash
# test_main.sh: every test of rtshoot on the branch over main, then the binary bin/rtshoot-r
cd ~/Source/choptuik-1328d/solver/rt/shoot
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-1328d/target-main RAYON_NUM_THREADS=4
nice -n 10 cargo test --profile quick -j 4 --features few-sizes -- --test-threads=1 $1; rc=$?; echo "test rc $rc"
nice -n 10 cargo build --profile quick -j 4 --features few-sizes && cp $CARGO_TARGET_DIR/quick/rtshoot ~/Source/out-1328d/bin/rtshoot-r; echo "build rc $?"
