cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3
while systemctl --user -q is-active rtc-d8c || systemctl --user -q is-active rtc-seg; do sleep 3; done
for m in 16 24 32; do echo "== D 20 M $m $(date -u +%H:%M:%S)"; $X newton d20/st_M$m.rts s2/s2_d20_M$m.rts; echo "rc $?"; done
echo "d20 done $(date -u)"
