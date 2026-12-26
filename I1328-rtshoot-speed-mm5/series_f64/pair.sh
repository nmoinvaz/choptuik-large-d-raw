cd ~/Source/out-crates/lad/new2
for c in "s4_D 7" "s4_M 6.5" "s6_J 11"; do set -- ${=c}
for f in 1 0; do echo "== $1 n $2 f64 $f $(date -u +%H:%M:%S) load $(uptime | sed "s/.*averages: //")"; /usr/bin/time -l nice -n 10 ./dd ../new/$1.txt $1_f$f.txt $2 0 4 20 1e-6 $f > $1_f$f.log 2>&1; egrep "it |solved|conv|real|peak|instr" $1_f$f.log; done; done; echo "all done"
