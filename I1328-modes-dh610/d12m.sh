cd ~/Source/out-rtC; base64 -d d12.b64 | tar xzf - 2>/dev/null; PY=$HOME/Source/venv-1274/bin/python; export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
while systemctl --user -q is-active rtc-d20m; do sleep 2; done
nodes=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9
for c in "12 64 32" "12 64 48" "16 48 32" "16 48 48"; do set -- $c; o=d20/n_D$1_M$3.rts
echo "== $o $(date -u +%H:%M:%S)"
$PY solver/rt/rt_shoot_map.py d20/A_D$1_M$2.npz $o --M=$3 --nodes=$nodes --bits=64 | tail -2 | cut -c1-260
./rtshoot_ref resid $o | tail -4
./rtshoot_ref newton $o d20/s_D$1_M$3.rts; echo "rc $?"
done; echo "d12m done $(date -u)"
