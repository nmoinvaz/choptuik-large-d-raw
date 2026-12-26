# lane10.sh: solution 3 on 96 points at D 4.7 and 5, against the 64-point values
cd ~/Source/out-rt3low; ~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 2s --timeout 2h fine.log > /dev/null
~/Source/venv-1326t/bin/python rt_low6.py fine rtwalk/s3 3 4.7 5 --exe=./rtl3 --threads=4 > fine96.log 2>&1; echo "END rc $?" >> fine96.log
