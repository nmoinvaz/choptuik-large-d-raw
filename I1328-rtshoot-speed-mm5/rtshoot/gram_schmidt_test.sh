export PATH=/opt/homebrew/bin:$HOME/.cargo/bin:$PATH CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-crates/rtgs/target
cd ~/Source/out-crates/rtgs/shoot || exit 1; date -u
/usr/bin/time -l nice -n 10 cargo test --features few-sizes --bins strong::tests; echo "rc $?"; date -u; echo "all done"
