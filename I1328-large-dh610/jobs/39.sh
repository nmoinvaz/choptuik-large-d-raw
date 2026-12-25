cd ~/Source/choptuik-1328d/solver/rt/shoot
( export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-1328d/target-main; nice -n 10 cargo build --profile quick -j 4 --features few-sizes && cp $CARGO_TARGET_DIR/quick/rtshoot ~/Source/out-1328d/bin/rtshoot-u ) || exit 1
cd ~/Source/out-1328d
V=60 Y=--taper=7 ./walk5.sh u n "40.020065 42.180364 43.90625 45.634923 47.740642 49.406905 51.691398 53.741398 55.972648 58.52882 60.93043 63.70336 66.238695 69.314901 72 75 78 82 86 90 95 100"
