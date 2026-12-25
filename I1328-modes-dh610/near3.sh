cd ~/Source/out-rtC; X=./rtshoot_b3; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3; mkdir -p bey
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
P="$PY py/solver/rt/rt_shoot_modes.py"
for n in s1_d3003_M32 s1_d305_M32 s1_d3003_M48 s1_d305_M48; do
m near/$n.rts --beyn=1.15,0.25,1.4,0.55,84,40 --out=bey/a_$n.bin
$P zeros near/$n.rts bey/a_$n.bin --im=-0.1,0.6 --out=bey/v_$n.bin
m near/$n.rts --vectors=bey/v_$n.bin > bey/v_$n.log 2>&1; cat bey/v_$n.log
$P kinds 1 near/$n.rts bey/v_$n.bin bey/v_$n.log
done
echo "near3 done $(date -u)"
