# the f64 Jacobian's orders: jk.sh "STATE ..." "JKT JKS;JKT JKS..." options
cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4
for s in $1; do echo "$2" | tr ';' '\n' | while read a b; do
echo "== $s jkt $a jks $b $3 $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
/usr/bin/time -f "%e s wall, %U s user, rc %x" nice -n 10 new/shoot/target/quick/rtshoot newton $s out/jk.rts --jkt=$a --jks=$b $3 < /dev/null
done; done
