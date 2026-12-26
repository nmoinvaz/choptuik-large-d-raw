# lane34.sh: solution 3's second setting near D 3.5, then the 64-point points at the high end with the present program (exact factors in the last stage)
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 2s --timeout 1h fine_3.08.log > /dev/null
~/Source/venv-1326t/bin/python rt_low12.py nodes rtwalk/s3 3 3.5 --up=1 --exe=./rtl6L --threads=4 > nodes3.log 2>&1; echo "END rc $?" >> nodes3.log
~/Source/venv-1326t/bin/python rt_low12.py fine rtwalk/s3 3 8.5 8.2 7.6 7 --exe=./rtl7 --threads=4 > fine64.log 2>&1; echo "END rc $?" >> fine64.log
