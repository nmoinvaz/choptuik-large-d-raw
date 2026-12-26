# lane50.sh: solution 3: other nodes at D 3.005 on 192 points
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 2s --timeout 4h s4d9/k8.log > /dev/null 2>&1
~/.local/bin/wait-arriba log --pattern "D 3.005: Delta|^END" --existing --interval 2s --timeout 4h rw3k.log > /dev/null 2>&1
[ $(df -m /System/Volumes/Data | awk "END{print \$4}") -gt 500 ] && $PY rt_low14.py nodes rtwalk/s3 3 3.005 --kc=384 --exe=./rtl6L --threads=4 > nodes10.log 2>&1; echo "END rc $?" >> nodes10.log
