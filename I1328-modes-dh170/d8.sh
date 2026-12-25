cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
while systemctl --user -q is-active rtc-ref; do sleep 3; done
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$HOME/Source/choptuik-1157/.venv/bin/python py/solver/rt/rt_shoot_modes.py"
for m in 16 24 32; do
n=s2_d8_M$m; m s2/$n.rts --beyn=0.7,0.25,0.9,0.55,72,48 --out=bey/a_$n.bin
$P zeros s2/$n.rts bey/a_$n.bin --im=-0.1,0.6 --out=bey/v_$n.bin
m s2/$n.rts --vectors=bey/v_$n.bin --refine=2 --out=bey/r_$n.bin > bey/r_$n.log 2>&1; cat bey/r_$n.log
$P kinds 2 s2/$n.rts bey/r_$n.bin bey/r_$n.log
done
echo "d8 done $(date -u)"
