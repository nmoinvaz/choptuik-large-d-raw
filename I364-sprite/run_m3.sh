#!/bin/sh
# one n0_inner.py --M=3 run per u*, 3 at a time
R=$HOME/raw364f/I364-sprite
cd $HOME/w364f/solver/proof
echo "0.0081 0.0101 0.012 0.0125 0.02 0.03 0.04 0.0111" | tr ' ' '\n' | xargs -P 3 -I{} sh -c "date -u > $R/inner_M3_u{}.log; nice -n 10 \$HOME/venv/bin/python n0_inner.py --M=3 --ustar={} --out=$R/inner_M3_u{}.json >> $R/inner_M3_u{}.log 2>&1; echo exit \$? >> $R/inner_M3_u{}.log; date -u >> $R/inner_M3_u{}.log"
