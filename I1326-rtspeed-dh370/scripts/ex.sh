#!/bin/bash
# ex.sh NAME PROFILE: build the bench example of ~/Source/out-rtA/NAME/shoot
cd ~/Source/out-rtA/$1/shoot
export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4
date -u > ../ex-$2.log
nice -n 10 cargo build --profile $2 --example bench ${3:-} >> ../ex-$2.log 2>&1
echo "build rc $?" >> ../ex-$2.log
date -u >> ../ex-$2.log
