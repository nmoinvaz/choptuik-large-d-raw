# one-thread times of the small parts, the runs interleaved: small.sh STATE N
cd ~/Source/out-rtA; export RAYON_NUM_THREADS=1
O=base/shoot/target/quick/examples/bench; N=new/shoot/target/quick/examples/bench
for i in $(seq $2); do
  for v in base newdd new; do
    case $v in base) c="$O states/$1.rts";; newdd) c="$N states/$1.rts --factors=dd";; new) c="$N states/$1.rts";; esac
    timeout ${4:-60} nice -n 10 stdbuf -oL $c 2>/dev/null | head -n ${3:-7} | sed "s/^/$v $i /"
  done
done
