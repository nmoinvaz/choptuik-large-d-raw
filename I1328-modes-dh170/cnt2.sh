cd ~/Source/out-rtC; X=./rtshoot_count; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-cnt; do sleep 3; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m s2/s2_d8_M24.rts --scan=0.05,2.45,49
m s2/s2_d8_M24.rts --box=0.05,1.9,-0.05,0.55
m s2/s2_d8_M24.rts --box=1.25,2.5,-0.05,0.55
m s2/s2_d8_M32.rts --box=0.05,1.9,-0.05,0.55
m s2/s2_d5_M24.rts --scan=0.05,3.65,73
m s2/s2_d5_M24.rts --box=0.05,3.0,-0.05,0.55
m s2/s2_d5_M32.rts --box=0.05,3.0,-0.05,0.55
m s2/s2_d4p13_M32.rts --scan=0.05,5.05,101
m s2/s2_d4p13_M32.rts --box=0.05,4.5,-0.05,0.55
echo "cnt2 done $(date -u)"
