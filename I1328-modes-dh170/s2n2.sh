cd ~/Source/out-rtC; X=./rtshoot_modes; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-modes3; do sleep 5; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M32.rts --box=0.2,0.7,-0.3,0.3
m got/d4_M32.rts --box=0.05,1.1,-0.25,0.75
m got/d4_M32.rts --rates=0.17 --mutate=coef
m got/d4_M32_coef.rts --rates=0.17,0.73 --mutate=coef
m s2/s2_d5_M32.rts --scan=0.05,1.25,25
m s2/s2_d5_M32.rts --box=0.05,1.25,-0.25,0.75
m s2/s2_d4p13_M32.rts --scan=0.05,1.25,25
m s2/s2_d4p13_M32.rts --box=0.05,1.25,-0.25,0.75
echo "s2n done $(date -u)"
