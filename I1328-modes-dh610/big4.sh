cd ~/Source/out-rtC; X=./rtshoot_b3; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-near4; do sleep 5; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
m low/D3.02_M96.rts --rates=1.35628 --poly=9 --span=1.34,1.37
m low/D3.02_M64.rts --rates=1.35628 --poly=10 --span=1.34,1.37
m low/D3.00621875_M96.rts --rates=1.5394 --poly=9 --span=1.525,1.555
m sol/moved_D3.05_M96.rts --rates=1.211 --poly=9 --span=1.195,1.225
echo "== quad, finer plan $(date -u +%H:%M:%S)"; $X newton sol/d4q_M64.rts sol/d4q2_M64.rts --prec=q --plan_tol=1e-45 --kt=60 --kc=100 --ks=100; echo "rc $?"
echo "big4 done $(date -u)"
