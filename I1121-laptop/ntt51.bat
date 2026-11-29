@echo off
cd /d C:\Users\nathan\Source\i1121\multidouble
git fetch -q origin wip/i1121-ntt-series >> ..\clone.log 2>&1
git checkout -q -B wip/i1121-ntt-series origin/wip/i1121-ntt-series >> ..\clone.log 2>&1
set CARGO_PROFILE_RELEASE_LTO=off
set CC=
set CXX=
set RUSTFLAGS=-C target-cpu=native
set CARGO_TARGET_DIR=C:\Users\nathan\Source\i1121\target-native
set L=C:\Users\nathan\Source\i1121\test-ntt-51c752a-native.log
date /t > %L%
time /t >> %L%
git log --oneline -n 1 >> %L%
cargo test --release -j2 --lib ntt >> %L% 2>&1
echo exit %errorlevel% >> %L%
time /t >> %L%
echo done > C:\Users\nathan\Source\i1121\ntt51.done
