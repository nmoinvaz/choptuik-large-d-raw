#!/bin/bash
# usage: lc.sh file.lean (path relative to lean/)  -> output in ~/outleandiag/out/<file>.out
export PATH=$HOME/.elan/bin:$PATH
cd ~/wleandiag/lean
f=$1
start=$(date +%s)
LEAN_NUM_THREADS=2 nice -n 10 lake env lean "$f" > ~/outleandiag/out/$(basename $f).out 2>&1
echo "EXIT $? after $(( $(date +%s) - start )) s" >> ~/outleandiag/out/$(basename $f).out
tail -n 60 ~/outleandiag/out/$(basename $f).out
