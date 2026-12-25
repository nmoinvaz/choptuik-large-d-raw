cd ~/Source/out-rtC; X=./rtshoot_st; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-cnt5 || systemctl --user -q is-active rtc-cnt6; do sleep 3; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M32.rts --rates=0.17 --mutate=coef
m got/d4_M32_coef.rts --rates=0.17,0.73 --mutate=coef
echo "cnt7 done $(date -u)"
