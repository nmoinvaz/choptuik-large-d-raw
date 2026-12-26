# lane64.sh: a half step to D 3.0019, then D 3.0017 again, on 256 points, 8 threads; then D 3.0017 on 192 points (5c) beside its second setting (5b), 4 threads each; rtl10
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; P=~/Source/venv-1326t/bin/python
$P rt_low16.py walk rtwalk/s3 3 3.0019 3.0017 --M=256 --kc=320 --exe=./rtl10 --threads=8 > rw3q.log 2>&1; R=$?; echo "END rc $R" >> rw3q.log
[ $R = 0 ] || { echo "END walk rc $R" > lane64.log; exit 1; }
($P rt_low16.py coarse rtwalk/s3 3 3.0017 --kc=256 --exe=./rtl10 --threads=4 > coarse192b.log 2>&1; echo "END rc $?" >> coarse192b.log) &
$P rt_low16.py nodes rtwalk/s3 3 3.0017 --kc=480 --tau_c=1e-9 --exe=./rtl10 --threads=4 > nodes256.log 2>&1; echo "END rc $?" >> nodes256.log
wait; echo "END rc 0" > lane64.log
