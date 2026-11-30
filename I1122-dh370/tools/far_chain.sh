#!/bin/bash
# far_chain.sh: setup, then hp release builds AJ and GJ in turn (the low-memory recipe of build_j.sh, 4 jobs, nice 10).
{
R=$HOME/Source/i1122
bash $R/far_setup.sh > $R/raw/I1122-dh370/far_setup.log 2>&1 || exit 1
for V in AJ GJ; do
  bash $R/build_j.sh $V plain
  echo "$(date -u +%T) build $V exit $(cat $R/raw/I1122-dh370/build_${V}_plain/exit.txt)" >> $R/raw/I1122-dh370/far_chain.log
done
exit
}
