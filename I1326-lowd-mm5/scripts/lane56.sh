# lane56.sh: second settings of solution 3 below D 3.01 with rtl10
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
~/Source/venv-1326t/bin/python rt_low15.py nodes rtwalk/s3 3 3.0026 3.0032 3.004 3.008 --kc=384 --exe=./rtl10 --threads=4 > nodes12.log 2>&1; echo "END rc $?" >> nodes12.log
