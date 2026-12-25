#!/bin/bash
# build.sh TAG: check, build and keep the binary as bin/rtshoot-TAG
cd ~/Source/choptuik-1328d/solver/rt/shoot
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_INCREMENTAL=1 CARGO_TARGET_DIR=$HOME/Source/out-1328d/target
date -u
nice -n 10 cargo check --profile quick -j 4 --features few-sizes 2>&1 | tail -80
nice -n 10 cargo build --profile quick -j 4 --features few-sizes 2>&1 | tail -5; rc=${PIPESTATUS[0]}
mkdir -p ~/Source/out-1328d/bin
[ $rc = 0 ] && cp $CARGO_TARGET_DIR/quick/rtshoot ~/Source/out-1328d/bin/rtshoot-$1
date -u; echo "build rc $rc"
