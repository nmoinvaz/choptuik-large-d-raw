#!/bin/bash
# build.sh NAME: the branch's rtshoot to bin/rtshoot-NAME
cd ~/Source/choptuik-1328d/solver/rt/shoot
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-1328d/target-main
nice -n 10 cargo build --profile quick -j ${J:-2} --features few-sizes && cp $CARGO_TARGET_DIR/quick/rtshoot ~/Source/out-1328d/bin/rtshoot-$1
