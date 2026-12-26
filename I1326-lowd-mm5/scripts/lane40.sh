# lane40.sh: solution 3: D 3.5 on 128 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 5s --timeout 3600s kick/3.037_1e-3.log > /dev/null 2>&1
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] && $PY rt_low14.py fine rtwalk/s3 3 3.5 --exe=./rtl6L --threads=4 > fine128b.log 2>&1; echo "END rc $?" >> fine128b.log
