cd ~/Source/out-rtC; X=./rtshoot_modes; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-hi2; do sleep 5; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s2/s2_d8_M32.rts --scan=0.05,1.25,25
m s2/s2_d8_M32.rts --box=0.05,1.25,-0.25,0.75
echo "s2 D8 done $(date -u)"
