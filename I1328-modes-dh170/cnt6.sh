cd ~/Source/out-rtC; X=./rtshoot_st; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-cnt5; do sleep 3; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m got/d4_M16.rts --poly=16 --span=1.0,1.4 --poly_bar=100
m got/d4_M16.rts --poly=16 --span=0.05,0.45 --poly_bar=100
m got/d4_M16.rts --poly=10 --span=0.70,0.76 --rates=0.733
m got/d4_M16.rts --rates=0.733
echo "cnt6 done $(date -u)"
