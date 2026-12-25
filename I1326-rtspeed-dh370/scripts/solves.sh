# whole solves from the same start: the new code's f64 and exact Jacobians and the base's
cd ~/Source/out-rtA; export RAYON_NUM_THREADS=4; mkdir -p out
N=new/shoot/target/quick/rtshoot; O=base/shoot/target/quick/rtshoot
for s in $1; do
  for v in f64 full base; do
    echo "== $s $v $(date -u +%H:%M:%S) $(uptime | sed 's/.*average/load/')"
    case $v in base) c="$O newton states/$s.rts out/$s-$v.rts";; *) c="$N newton states/$s.rts out/$s-$v.rts --jac=$v";; esac
    /usr/bin/time -f "%e s wall, %U s user, rc %x" nice -n 10 $c $2
  done
done
echo "done"
