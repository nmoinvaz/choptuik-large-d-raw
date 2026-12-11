#!/bin/sh
# wait for the mutation matrix (88 logs, none running) and chain2
while [ $(ls REVIEW_OUT/mut/logs/*.log 2>/dev/null | wc -l) -lt 88 ] || ps -eo cmd | grep -q "[e]nclose_mut.py"; do sleep 10; done
echo matrix done
while ! grep -q "chain2 done" REVIEW_OUT/runs/chain2.log 2>/dev/null; do sleep 10; done
echo chain2 done
