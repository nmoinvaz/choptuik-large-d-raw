cd ~/Source/out-rtC
while systemctl --user -q is-active rtc-hi2; do sleep 5; done
(cd code2/shoot; base64 -d ../../src4.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs; export RUSTFLAGS="-C target-cpu=x86-64-v3"; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u)
X=code2/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s2/s2_d8_M32.rts --scan=0.05,1.25,25
m s2/s2_d8_M32.rts --box=0.05,1.25,-0.25,0.75
echo "s2 D8 done $(date -u)"
