# lane63.sh: after D 3.0017 on 256 points: its solve on 192 points (5c) and its second setting on 256 (5b), side by side, 4 threads each; rtl10
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1; P=~/Source/venv-1326t/bin/python
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 2h rw3p.log > /dev/null 2>&1
grep -q "^END rc 0" rw3p.log || { echo "END D 3.0017 not solved" > lane63.log; exit 1; }
($P rt_low16.py coarse rtwalk/s3 3 3.0017 --kc=256 --exe=./rtl10 --threads=4 > coarse192b.log 2>&1; echo "END rc $?" >> coarse192b.log) &
$P rt_low16.py nodes rtwalk/s3 3 3.0017 --kc=480 --tau_c=1e-9 --exe=./rtl10 --threads=4 > nodes256.log 2>&1; echo "END rc $?" >> nodes256.log
wait; echo "END rc 0" > lane63.log
