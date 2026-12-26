export PATH=/opt/homebrew/bin:$HOME/.cargo/bin:$PATH CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-crates/rtgs/target
cd ~/Source/out-crates/rtgs/bench || exit 1; date -u
/usr/bin/time -l nice -n 10 cargo build --release --features large-sizes; echo "rc $?"; date -u; echo "all done"
