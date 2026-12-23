#!/bin/bash
# pushraw.sh MESSAGE : copy the outputs into the raw worktree and push (never run during a pull of the live clone)
set -e
R=/home/nathan/Source/choptuik-large-d-raw-360s5
F=$R/I360-dh170/echo_zeros_M5
O=/home/nathan/Source/out-360s5
mkdir -p $F
rsync -a --max-size=85M --exclude='*.sh' --exclude='raw_zero_p.txt' $O/ $F/
cp $O/*.sh $F/ 2>/dev/null || true
cd $R
python3 make_index.py >/dev/null
git add I360-dh170/echo_zeros_M5 INDEX.md
git commit -q -m "I360-dh170/echo_zeros_M5: $1" || exit 0
git pull -q --rebase origin main
git push -q origin HEAD:main
git log --oneline -1
