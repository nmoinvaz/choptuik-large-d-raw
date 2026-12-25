cd ~/Source/out-rtC/mv; X=../code/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-hi2 || systemctl --user -q is-active rtc-s2m2; do sleep 5; done
for m in 64 96; do echo "== moved_D3.05_M$m $(date -u +%H:%M:%S)"; $X newton moved_D3.05_M$m.rts ../sol/moved_D3.05_M$m.rts; echo "rc $?"; done
echo "== quad, finer plan $(date -u +%H:%M:%S)"; $X newton ../sol/d4q_M64.rts ../sol/d4q2_M64.rts --prec=q --plan_tol=1e-45 --kt=60 --kc=100 --ks=100; echo "rc $?"; echo "mv done $(date -u)"
