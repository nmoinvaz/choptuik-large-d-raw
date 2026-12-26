# lane33.sh DS...: solution 3's 128-point states again on 192 points, on nodes nearer to both ends (rtshoot regrid's own rule); the log is fine_$1.log
cd ~/Source/out-rt3low; L=fine_$1.log
~/Source/venv-1326t/bin/python rt_low11.py fine rtwalk/s3 3 "$@" --nodes=0.042,0.178,0.284,0.389,0.495,0.6,0.705,0.81,0.915 --exe=./rtl6L --threads=4 > $L 2>&1; echo "END rc $?" >> $L
