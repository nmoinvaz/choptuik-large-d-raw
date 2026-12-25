cd ~/rtc; export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=4
for v in old new; do (cd $v/shoot && cargo build --profile quick --features all-sizes > ../../build_$v.log 2>&1; echo "$v rc $?" >> ../../build_$v.log) & done; wait
echo "built $(date -u)" > built.log
