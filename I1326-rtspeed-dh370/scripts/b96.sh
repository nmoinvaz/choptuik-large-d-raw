cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
nice -n 10 base/shoot/target/quick/examples/bench states/a4_96.rts --full=1 > base/bench96.txt 2>&1
echo "bench96 rc $?" >> base/bench96.txt; uptime >> base/bench96.txt
/bin/bash ex.sh new quick
