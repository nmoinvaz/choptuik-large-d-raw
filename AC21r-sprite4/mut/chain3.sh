#!/bin/zsh
while ! grep -q "chain2 done" REVIEW_OUT/runs/chain2.log 2>/dev/null; do sleep 10; done
cd REVIEW_OUT/mut
cat jobs_fix.txt | xargs -P 1 -L 1 ./job_fix.sh
echo chain3 done > REVIEW_OUT/runs/chain3.log
