#!/bin/bash
K=~/Source/choptuik-large-d-raw/I1153-dh170/kernel_ab/fused
cd ~/Source/choptuik-kab-f/hp
date -u '+start %F %R'
RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4 /usr/bin/time -v nice -n 10 cargo test --locked --profile release-dev --lib cols_ -- --nocapture
echo "cargo test exit $?"
date -u '+end %F %R'
