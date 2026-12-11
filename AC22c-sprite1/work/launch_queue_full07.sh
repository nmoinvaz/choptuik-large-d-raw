#!/bin/bash
echo $$ > ~/outac22c/pids/queue_$(basename $1).pid
cat $1 | xargs -P $2 -L 1 ~/outac22c/work/run_full07.sh
