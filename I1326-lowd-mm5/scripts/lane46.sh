# lane46.sh: solution 3: other nodes at D 3.01 on 192 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] && $PY rt_low14.py nodes rtwalk/s3 3 3.01 --kc=384 --exe=./rtl6L --threads=4 > nodes8.log 2>&1; echo "END rc $?" >> nodes8.log
# then solution 4 at D 9 on 64 points from the solved i9.rts, exact factors at every stage, down to 1e-28
./rtl6L newton s4d9/i9.rts s4d9/deep2.rts --kc=160 --ks=320 --weak=160 --tau_c=1e-11 --plan_tol=1e-32 --pass=1e-6 --tol=1e-8 --noise=1e-26,1e-28 --iter=10 > s4d9/deep2.log 2>&1; echo "END rc $?" >> s4d9/deep2.log
