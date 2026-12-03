#!/bin/bash
# Kernel cost of fixed-point ball ops: MicroF_<op>_<n>.lean evaluates n ops under decide +kernel.
# Per-op cost = (user(5010) - user(10))/5000, less the loop-only baseline (int).
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
H=scratch1135/head
for name in int mul cmul; do
  for n in 10 1010 5010; do
    /usr/bin/time -p env LEAN_NUM_THREADS=2 nice -n 10 timeout 300 lake env lean $H/MicroF_${name}_$n.lean \
      > $H/microF_run.log 2> $H/microF_run.time
    echo "$name $n exit $? $(grep -E '^user' $H/microF_run.time) $(head -c 120 $H/microF_run.log)"
  done
done
exit
}
