#!/bin/bash
# A then B, one at a time (#1122)
{
R=$HOME/Source/i1122
for V in A B; do
  bash $R/build.sh $V
  [ "$(cat $R/out_$V/exit.txt)" = "exit 0" ] || { echo "$V failed: $(cat $R/out_$V/exit.txt)" > $R/build_seq.stop; exit 1; }
done
echo done > $R/build_seq.stop
exit
}
