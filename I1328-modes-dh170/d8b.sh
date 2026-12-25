cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
PY=$HOME/Source/choptuik-1157/.venv/bin/python; P="$PY py/solver/rt/rt_shoot_modes.py"
for m in 16 24; do
n=s2_d8_M$m; K=$(sed -n 's/^n //p' s2/$n.rts)
$PY seed.py bey/s_$n.bin $((K-1)) 0.375 0.575 0.875
m s2/$n.rts --vectors=bey/s_$n.bin --refine=6 --out=bey/t_$n.bin > bey/t_$n.log 2>&1; cat bey/t_$n.log
$P kinds 2 s2/$n.rts bey/t_$n.bin bey/t_$n.log
m s2/$n.rts --box=0.32,2.5,-0.05,0.55
m s2/$n.rts --beyn=1.35,0.25,1.1,0.6,64,24 --out=bey/a_$n.bin
$P zeros s2/$n.rts bey/a_$n.bin --im=-0.1,0.6 --out=bey/v_$n.bin
done
echo "d8b done $(date -u)"
