cd ~/Source/out-rtC/code3; export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=haswell" CARGO_BUILD_JOBS=3 CARGO_TARGET_DIR=$HOME/Source/out-rtC/code2/shoot/target
cargo build --locked --profile quick --features all-sizes -j 3; echo "build rc $?"; date -u
