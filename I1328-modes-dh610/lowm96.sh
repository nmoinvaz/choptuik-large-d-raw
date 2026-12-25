cd ~/Source/out-rtC; X=code2/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-s2m2 || systemctl --user -q is-active rtc-mv2; do sleep 5; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m low/D3.02_M96.rts --rates=1.35628
m sol/moved_D3.05_M96.rts --rates=1.211
echo "lowm96 done $(date -u)"
