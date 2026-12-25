cd ~/Source/out-rtC/shoot; base64 -d ../src2.b64 | tar xzf - 2>/dev/null; touch src/main.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; echo "build rc $?"
cd ..; X=shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3; date -u
$X modes got/d4_M32.rts --scan=0.02,1.1,55; echo "rc $?"; date -u
