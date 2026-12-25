#!/bin/bash
# build.sh NAME PROFILE [ARGS]: build ~/Source/out-rtA/NAME/shoot
cd ~/Source/out-rtA/$1/shoot
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4
date -u > ../build.log
nice -n 10 cargo build --profile $2 ${@:3} --examples >> ../build.log 2>&1
echo "build rc $?" >> ../build.log
date -u >> ../build.log
