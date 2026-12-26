#!/bin/bash
# usage: lcbg.sh file.lean ; run in background; result in ~/outleandiag/out/<name>.out
export PATH=$HOME/.elan/bin:$PATH
cd ~/wleandiag/lean
f=$1
o=~/outleandiag/out/$(basename $f).out
start=$(date +%s)
LEAN_NUM_THREADS=2 nice -n 10 lake env lean "$f" > $o 2>&1
echo "EXIT $? after $(( $(date +%s) - start )) s" >> $o
