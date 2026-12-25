#!/bin/bash
# build_main.sh: bin/rtshoot-m, rtshoot as on origin/main (main-src)
cd ~/Source/out-1328d/main-src/solver/rt/shoot
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-1328d/target-origin
nice -n 10 cargo build --profile quick -j 4 && cp $CARGO_TARGET_DIR/quick/rtshoot ~/Source/out-1328d/bin/rtshoot-m; echo "build rc $?"
