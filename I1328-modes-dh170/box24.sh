cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-d8d || systemctl --user -q is-active rtc-d20; do sleep 3; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s2/s2_d8_M24.rts --box=0.325,2.5,-0.05,0.55
m got/d4_M24.rts --box=1.1,2.5,-0.05,0.55
m got/d4_M24.rts --box=0.05,1.1,-0.05,0.55
echo "box24 done $(date -u)"
