cd ~/Source/out-rtC; X=./rtshoot_modes; export RAYON_NUM_THREADS=3; B=~/Source/out-rtwalk/lowB
while systemctl --user -q is-active rtc-s2n2; do sleep 5; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m $B/D3.05.rts --rates=1.211
m $B/D3.02.rts --rates=1.35628
m $B/D3.05.rts --rates=1.211 --mutate=coef
echo "lowm64 done $(date -u)"
