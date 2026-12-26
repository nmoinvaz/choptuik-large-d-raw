# lane58.sh: solution 3 at D 3.0026 on 256 points from its state on 192, after D 3.0021 on 256; 8 threads when the held solves of solution 4 have ended, else 4
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 2h rw3o.log > /dev/null 2>&1
T=8; pgrep -f "rth[45] newton" > /dev/null && T=4; echo "$T threads" > lane58.log
~/Source/venv-1326t/bin/python rt_low15.py fine rtwalk/s3 3 3.0026 --kc=320 --exe=./rtl10 --threads=$T > fine256.log 2>&1; echo "END rc $?" >> fine256.log
