# lane36.sh: solution 3: the points whose constraint is above 1e-6, on the next number of points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 5s --timeout 3600s fine64b.log > /dev/null 2>&1
$PY rt_low13.py fine rtwalk/s3 3 3.35 3.4 3.55 --exe=./rtl6L --threads=4 > fine128.log 2>&1; echo "END rc $?" >> fine128.log
$PY rt_low13.py fine rtwalk/s3 3 4.05 4.1 4.16 4.22 4.28 --exe=./rtl6L --threads=4 > fine96.log 2>&1; echo "END rc $?" >> fine96.log
