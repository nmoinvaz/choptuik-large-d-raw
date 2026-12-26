#!/bin/bash
# usage: run.sh  -> sends go, waits for done to change, prints error summary
cd ~/outleandiag/dev
old=$(cat done); touch go
for i in $(seq 1 600); do sleep 3; [ "$(cat done)" != "$old" ] && break; done
head -1 result.txt; python3 errs.py result.txt ${1:-60}
