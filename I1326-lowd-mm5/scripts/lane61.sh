# lane61.sh: solution 3, D 3.0021 on 192 points from its state on 256 (rule 5c), then D 3.0017 on 256 points; rtl10, 4 threads
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; P=~/Source/venv-1326t/bin/python
$P rt_low16.py coarse rtwalk/s3 3 3.0021 --kc=256 --exe=./rtl10 --threads=4 > coarse192.log 2>&1; echo "END rc $?" >> coarse192.log
$P rt_low16.py walk rtwalk/s3 3 3.0017 --M=256 --kc=320 --exe=./rtl10 --threads=4 > rw3p.log 2>&1; echo "END rc $?" >> rw3p.log
