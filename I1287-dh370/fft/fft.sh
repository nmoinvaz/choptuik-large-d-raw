#!/bin/bash
F=~/Source/choptuik-large-d-raw/I1287-dh370/fft; mkdir -p $F
cd ~/Source/multidouble-298 || exit 1
git fetch -q origin perf/dmat-fft; echo "fetch rc $?" >> $F/stamps.log
git worktree add --detach ~/Source/multidouble-fft 8da52643 >> $F/stamps.log 2>&1; echo "worktree rc $?" >> $F/stamps.log
cd ~/Source/multidouble-fft || exit 1
git log --oneline -1 >> $F/stamps.log; rustc --version >> $F/stamps.log
export RUSTFLAGS='-C target-cpu=native' CARGO_BUILD_JOBS=4
s=$(date -u '+%T'); nice -n 10 cargo test --release --features mutate --test dmat_fft > $F/fft_tests_full.txt 2>&1; rc=$?; tail -8 $F/fft_tests_full.txt > $F/fft_tests.txt; echo "test: start $s end $(date -u '+%T') rc $rc load $(cut -d' ' -f1-3 /proc/loadavg)" >> $F/stamps.log
s=$(date -u '+%T'); nice -n 10 cargo build --release --example dmat_fft > $F/build.txt 2>&1; rc=$?; echo "build: start $s end $(date -u '+%T') rc $rc" >> $F/stamps.log
[ $rc = 0 ] || exit 1
for t in 1 1b; do s=$(date -u '+%T'); l=$(cut -d' ' -f1-3 /proc/loadavg); THREADS=1 nice -n 10 ./target/release/examples/dmat_fft > $F/threads_$t.txt 2>&1; rc=$?; echo "threads_$t: THREADS=1 start $s end $(date -u '+%T') rc $rc load before $l" >> $F/stamps.log; done
echo done >> $F/stamps.log
