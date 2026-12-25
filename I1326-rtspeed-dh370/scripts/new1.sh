cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
/bin/bash ex.sh new quick
grep -q "build rc 0" new/ex-quick.log || exit 1
nice -n 10 new/shoot/target/quick/examples/bench states/a4.rts --full=1 --ends=1 --dtn=1 > new/bench48.txt 2>&1
echo "rc $?" >> new/bench48.txt
