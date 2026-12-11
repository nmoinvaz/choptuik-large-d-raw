#!/bin/bash
# launch_queue.sh queuefile nproc
echo $$ > ~/outac22c/pids/queue_$(basename $1).pid
cat $1 | xargs -P $2 -L 1 ~/outac22c/work/run_chain.sh
