while systemctl --user -q is-active rtc-cond; do sleep 5; done
cd ~/Source/out-rtC; X=shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=3
date -u
for f in d4_M32 d4_M48; do echo "== $f"; $X modes got/$f.rts --rates=0.7,0.17,0.01 --box=0.05,1.2,-0.25,0.25; echo "rc $?"; date -u; done
