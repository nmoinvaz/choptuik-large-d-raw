#!/bin/sh
# wait until n log files exist in the mutation folder
n=$1
while [ $(ls REVIEW_OUT/mut/logs/*.log 2>/dev/null | wc -l) -lt $n ]; do sleep 10; done
echo "have $n logs"
