#!/bin/sh
# n0_inner.py --M=5, one run per u*, $1 at a time, u* list in $2
R=$HOME/raw364f/I364-sprite
cd $HOME/w364f/solver/proof
echo "$2" | tr ' ' '\n' | xargs -P $1 -I{} sh -c "date -u > $R/inner_M5_u{}.log; nice -n 10 \$HOME/venv/bin/python n0_inner.py --M=5 --ustar={} --out=$R/inner_M5_u{}.json >> $R/inner_M5_u{}.log 2>&1; echo exit \$? >> $R/inner_M5_u{}.log; date -u >> $R/inner_M5_u{}.log"
