#!/bin/bash
# the two controls that change one digit of an entry of G_slow (rows D and C slots, columns S and C slots)
cd $HOME/Source/choptuik-370rest/solver/proof || exit 1
O=$HOME/Source/raw-i1162/I370-dh170/rest/m5_1e-16
X=$(grep -o -- '--x=[^ ]*' $O/run.sh)
for name in ctl_slow_a ctl_slow_b; do
  tag=reload_$name
  date -u '+%Y-%m-%d %H:%M:%S' > $O/$tag.start
  OPENBLAS_NUM_THREADS=1 nice -n 10 $HOME/Source/choptuik-large-d/.venv/bin/python -u lemma6_jump_M.py --M=5 --box=$HOME/Source/raw-i1162/I97-macm3/A_M2_6a_M5_sub1e-16.json $X --rp=0.08 --k=20 --verbose --load-B=$O/$name.json --json=$O/$tag.json > $O/$tag.log 2>&1
  echo $? > $O/$tag.rc
  date -u '+%Y-%m-%d %H:%M:%S' > $O/$tag.end
done
