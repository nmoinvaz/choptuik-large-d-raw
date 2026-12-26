# w8.sh: solution 4 at D 9: the map from form A on 192, 256 and 320 points, keeping 24 harmonics (one thread each)
cd ~/Source/out-rt3start/w6; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1; PY=~/Source/venv-1326k/bin/python
for g in 192 256 320; do (nice -n 5 $PY ../repo/solver/rt/rt_shoot_map.py D9_top0.99_g$g.A.npz m${g}_c24.rts --M=96 --cut=24 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9 > m${g}_c24.log 2>&1; echo "END rc $?" >> m${g}_c24.log) & done; wait
