#!/bin/bash
# run_F.sh TAG STATE KF PLANT REF: b3_diag3 --path=F --noweak from STATE with PLANT, one thread, nice 10, 10 steps; json and log in diagF/
F=$HOME/Source/choptuik-large-d-raw/I1198-dh170
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
tag=$1
cd $HOME/Source/choptuik-1198/hp || exit 1
date -u "+%Y-%m-%d %H:%M:%S start $tag"
nice -n 10 timeout 3600 $PY $F/b3_diag3.py $F/diagF/$tag.json $2 $3 $4 1 --path=F --noweak --steps=10 --ref=$5
echo "exit $?"
date -u "+%Y-%m-%d %H:%M:%S end $tag"
