# lane48.sh: solution 3: other nodes at D 3.028 on 192 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] && $PY rt_low14.py nodes rtwalk/s3 3 3.028 --kc=384 --exe=./rtl6L --threads=4 > nodes9.log 2>&1; echo "END rc $?" >> nodes9.log
