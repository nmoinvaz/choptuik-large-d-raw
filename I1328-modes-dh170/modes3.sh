cd ~/Source/out-rtC/shoot; base64 -d ../src3.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3; date -u; cargo build --profile quick -j 3 2>&1 | tail -1
cd ..; X=shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3; date -u
$X modes got/d4_M32.rts --rates=0.73,0.17; echo "rc $?"; date -u
$X modes got/d4_M32.rts --rates=0.73 --mutate=coef; echo "coef rc $?"; date -u
$X modes got/d4_M48.rts --rates=0.73,0.17; echo "M48 rc $?"; date -u
$X modes got/d4_M32.rts --box=0.05,1.1,-0.3,0.3; echo "box rc $?"; date -u
