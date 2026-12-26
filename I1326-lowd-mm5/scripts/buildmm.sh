# buildmm.sh: rtshoot of merge/rt-fast (fa05f41b9) with 128 to 256 points
export PATH=$HOME/.cargo/bin:$PATH; cd ~/Source/out-lowd/rtfast/solver/rt/shoot; date -u +%T > ~/Source/out-lowd/buildmm.log
CARGO_TARGET_DIR=$HOME/Source/out-lowd/target RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3 nice -n 10 cargo build --release --locked --features large-sizes >> ~/Source/out-lowd/buildmm.log 2>&1
echo "END rc $? $(date -u +%T)" >> ~/Source/out-lowd/buildmm.log
