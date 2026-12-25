cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
$HOME/.local/bin/wait-arriba unit --timeout 6h rtc-d12e
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$HOME/Source/choptuik-1157/.venv/bin/python py/solver/rt/rt_shoot_modes.py"
$P lift s2/s2_d8_M24.rts bey/x_s2_d8_M24_0.bin s2/s2_d8_M32.rts bey/l_g8.bin
m s2/s2_d8_M32.rts --vectors=bey/l_g8.bin --refine=2 --out=bey/r_g8.bin > bey/r_g8.log 2>&1; cat bey/r_g8.log
$P kinds 2 s2/s2_d8_M32.rts bey/r_g8.bin bey/r_g8.log
for n in 24 32; do a=s1_d305_M$n
m s2/$a.rts --beyn=1.05,0.25,1.1,0.6,64,24 --out=bey/a_$a.bin
$P zeros s2/$a.rts bey/a_$a.bin --im=-0.02,0.6 --out=bey/v_$a.bin
m s2/$a.rts --vectors=bey/v_$a.bin --refine=2 --out=bey/r_$a.bin > bey/r_$a.log 2>&1; cat bey/r_$a.log
$P kinds 1 s2/$a.rts bey/r_$a.bin bey/r_$a.log --csv=d305.csv
done
for n in 24 32; do m s2/s1_d305_M$n.rts --box=0.05,2.2,-0.02,0.52; done
echo "after done $(date -u)"
