#!/bin/bash
# launch_queue_full.sh queuefile nproc : lines "name j_lo j_hi prec N" run by run_full.sh
echo $$ > ~/outac22c/pids/queue_$(basename $1).pid
cat $1 | xargs -P $2 -L 1 ~/outac22c/work/run_full.sh
