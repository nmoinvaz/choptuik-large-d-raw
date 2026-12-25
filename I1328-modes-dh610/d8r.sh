cd ~/Source/out-rtC; X=code2/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-mv2; do sleep 5; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s2/s2_d8_M32.rts --rates=0.1385,0.375,0.575,0.875
m s2/s2_d8_M48.rts --rates=0.375,0.575,0.875
m low/D3.02_M96.rts --rates=1.35628
m low/D3.00621875_M96.rts --rates=1.5395
m sol/moved_D3.05_M96.rts --rates=1.211
echo "d8r done $(date -u)"
