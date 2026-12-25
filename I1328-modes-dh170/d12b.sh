cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
$HOME/.local/bin/wait-arriba unit --timeout 6h rtc-all1
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$HOME/Source/choptuik-1157/.venv/bin/python py/solver/rt/rt_shoot_modes.py"
$X newton s2/st12_M24.rts s2/s2_d12_M24.rts; echo "rc $?"
for n in 24 32; do a=s2_d12_M$n
m s2/$a.rts --beyn=0.52,0.25,0.32,0.5,64,24 --out=bey/a_$a.bin
$P zeros s2/$a.rts bey/a_$a.bin --im=-0.02,0.6 --out=bey/v_$a.bin
m s2/$a.rts --vectors=bey/v_$a.bin --refine=2 --out=bey/r_$a.bin > bey/r_$a.log 2>&1; cat bey/r_$a.log
$P kinds 2 s2/$a.rts bey/r_$a.bin bey/r_$a.log --csv=d12.csv
done
echo "d12b done $(date -u)"
