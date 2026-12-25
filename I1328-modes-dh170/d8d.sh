cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
PY=$HOME/Source/choptuik-1157/.venv/bin/python; P="$PY py/solver/rt/rt_shoot_modes.py"
m s2/s2_d8_M24.rts --scan=0.004,0.324,81
for m in 16 24; do n=s2_d8_M$m; for c in 0 0.25 0.5; do
m s2/$n.rts --beyn=0.18,$c,0.17,0.14,48,20 --out=bey/b_$n.bin
$PY sv.py bey/b_$n.bin
$P zeros s2/$n.rts bey/b_$n.bin --im=-0.2,0.7 --out=bey/w_${n}_$c.bin
done; done
echo "d8d done $(date -u)"
