#!/bin/bash
# CPU time of each kernel check of Route3HeadChecks, one Lean process with one thread, run from lean/. The import-only
# baseline runs before, between the families and after, so that its cost can be subtracted.
{
cd /Users/nathan/Source/choptuik-1135/lean || exit 1
T=scratch1135/head/timing
L=$T/timing.log
echo "$(date -u '+%Y-%m-%d %H:%M') start $(git rev-parse HEAD) $(sysctl -n machdep.cpu.brand_string)" > $L
one() {
  /usr/bin/time -p env LEAN_NUM_THREADS=1 timeout 1800 nice -n 10 lake env lean $T/$2 > $T/out_$1.txt 2> $T/time_$1.txt
  e=$?
  echo "$1 $2 exit $e $(awk '/^real|^user|^sys/{printf "%s %s ", $1, $2}' $T/time_$1.txt)load $(sysctl -n vm.loadavg | awk '{print $2}')" >> $L
}
one base0 base.lean
prev=
while read fam nu f; do
  if [ -n "$prev" ] && [ "$fam" != "$prev" ]; then one base_$fam base.lean; fi
  prev=$fam
  one ${fam}_$nu $f
done < $T/cases.txt
one base_end base.lean
echo "$(date -u '+%Y-%m-%d %H:%M') done" >> $L
exit
}
