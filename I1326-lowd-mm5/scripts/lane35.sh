# lane35.sh: solution 3: other nodes at D 3.067 on 192 points, then D 8.2 on 64 points with exact factors at every stage
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
$PY rt_low13.py nodes rtwalk/s3 3 3.067 --kc=288 --exe=./rtl6L --threads=4 > nodes4.log 2>&1; echo "END rc $?" >> nodes4.log
$PY rt_low13.py fine rtwalk/s3 3 8.2 --slow --exe=./rtl7 --threads=4 > fine64b.log 2>&1; echo "END rc $?" >> fine64b.log
