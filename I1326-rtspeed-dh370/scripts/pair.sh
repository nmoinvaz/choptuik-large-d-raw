cd ~/Source/out-rtA; export RAYON_NUM_THREADS=${4:-4}
for i in 1 2 3; do for v in $2; do
echo "== $v $i $(uptime | sed 's/.*average/load/')"
nice -n 10 $v/shoot/target/quick/examples/bench states/$1.rts $3 | grep -v "exact one\|Jacobian"
done; done
echo "rc $?"
