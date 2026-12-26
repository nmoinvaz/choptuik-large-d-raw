# lane39.sh: solution 3: D 3.35, 3.4 and 3.55 on 128 points; D 3.037 on 192 points from a moved start
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python; W=rtwalk/s3
$PY rt_low14.py fine $W 3 3.35 3.4 3.55 --exe=./rtl6L --threads=4 > fine128.log 2>&1; echo "END rc $?" >> fine128.log
./rtl6L newton $W/M192/3.037.rts kick/3.037_1e-3.rts --kick=1e-3 --kc=384 --ks=240 --weak=416 --fast=1 --iter=8 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > kick/3.037_1e-3.log 2>&1; echo "END rc $?" >> kick/3.037_1e-3.log
