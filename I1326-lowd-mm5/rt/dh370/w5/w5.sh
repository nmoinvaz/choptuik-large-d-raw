# w5.sh: solution 3's points whose constraint is above 1e-6 on the next number of points
cd ~/Source/out-rt3start/w5; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; PY=~/Source/venv-1326k/bin/python; X=~/Source/out-rt3start/target/quick/rtshoot
$PY rt_low.py fine s3 3 4.16 4.22 4.28 --exe=$X --threads=4 > fine96.log 2>&1; echo "END rc $?" >> fine96.log
$PY rt_low.py fine s3 3 3.35 3.4 3.55 --exe=$X --threads=4 > fine128.log 2>&1; echo "END rc $?" >> fine128.log
