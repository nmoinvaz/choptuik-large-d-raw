#!/bin/bash
# run_queue.sh QUEUE: each non-comment line is the arguments of run_one.sh, run in order
while read -r line; do
    case "$line" in ''|'#'*) continue ;; esac
    bash "$HOME/out424/run_one.sh" $line
done < "$1"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') UTC queue $1 done"
