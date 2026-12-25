cd ~/Source/out-rtC
while ! grep -q "== quad" mv.log; do sleep 3; done
systemctl --user stop rtc-mv2
(cd code2/shoot; base64 -d ../../src9.b64 | tar xzf - 2>/dev/null; touch src/main.rs; sha1sum src/main.rs src/stair.rs; export RUSTFLAGS="-C target-cpu=x86-64-v3"; date -u; cargo build --profile quick -j 3 2>&1 | tail -1; date -u)
cp code2/shoot/target/quick/rtshoot rtshoot_st; X=./rtshoot_st; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m sol/moved_D3.05_M64.rts --rates=1.211 --poly=10 --span=1.18,1.24 --time=1
m low/D3.02_M96.rts --rates=1.35628 --poly=9 --span=1.34,1.37 --time=1
m low/D3.00621875_M96.rts --rates=1.5394 --poly=9 --span=1.525,1.555
m sol/moved_D3.05_M96.rts --rates=1.211 --poly=9 --span=1.195,1.225
m s2/s2_d8_M48.rts --poly=20 --span=0.05,1.45 --rates=0.1385,0.375,0.575,0.875
echo "== quad, finer plan $(date -u +%H:%M:%S)"; $X newton sol/d4q_M64.rts sol/d4q2_M64.rts --prec=q --plan_tol=1e-45 --kt=60 --kc=100 --ks=100; echo "rc $?"
echo "big done $(date -u)"
