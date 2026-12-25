cd ~/Source/out-rtC; base64 -d d20.b64 | tar xzf - 2>/dev/null; PY=$HOME/Source/venv-1274/bin/python; export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
for last in 0.9 0.8,0.85,0.9,0.95; do for m in 32 48; do o=d20/n_M${m}_$(echo $last | tr -d ,.).rts
case $last in 0.9) nodes=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9;; *) nodes=0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,$last;; esac
echo "== $o $(date -u +%H:%M:%S)"
$PY solver/rt/rt_shoot_map.py d20/A_D20_M48.npz $o --M=$m --nodes=$nodes --bits=64 | tail -2 | cut -c1-260
./rtshoot_ref resid $o | tail -4
./rtshoot_ref newton $o d20/s_$(basename $o); echo "rc $?"
done; done; echo "d20m done $(date -u)"
