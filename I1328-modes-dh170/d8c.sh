cd ~/Source/out-rtC; X=./rtshoot_ref; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; $X modes "$@"; echo "rc $?"; }
PY=$HOME/Source/choptuik-1157/.venv/bin/python; P="$PY py/solver/rt/rt_shoot_modes.py"
v=bey/v_s2_d8_M16.bin; from=s2_d8_M16
for m in 16 24 32; do
n=s2_d8_M$m
if [ $m != 16 ]; then $P lift s2/$from.rts $v s2/$n.rts bey/l_$n.bin; v=bey/l_$n.bin; fi
m s2/$n.rts --vectors=$v --refine=3 --out=bey/r_$n.bin > bey/r_$n.log 2>&1; cat bey/r_$n.log
$P kinds 2 s2/$n.rts bey/r_$n.bin bey/r_$n.log --csv=d8.csv
v=bey/r_$n.bin; from=$n
done
m s2/s2_d8_M24.rts --box=0.325,2.5,-0.05,0.55
echo "d8c done $(date -u)"
