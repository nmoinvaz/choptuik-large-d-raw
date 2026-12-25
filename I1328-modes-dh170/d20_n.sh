cd ~/Source/out-rtC; export RAYON_NUM_THREADS=3
for b in 0.1535,0.1595,-0.003,0.003 0.292,0.298,-0.003,0.003; do echo "== box $b $(date -u +%H:%M:%S)"; ./rtshoot_ref modes s2/s2_d8_M24.rts --box=$b; done
cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3
for m in 16 24 32; do echo "== D 20 M $m $(date -u +%H:%M:%S)"; $X newton d20/st_M$m.rts s2/s2_d20_M$m.rts; echo "rc $?"; done
echo "d20 done $(date -u)"
