#!/usr/bin/env bash
# usage: count_job.sh NAME ARGS...   (ARGS go to `euler_nonradial_checks.py count`); writes counts/NAME.json, .err, .exit
# CORES (cpu list) pins the job; the runs are single-process.
out=$HOME/Source/ac75d-raw-stage/AC75d-dh370/counts
cd $HOME/Source/choptuik-ac75d
name=$1; shift
echo "$(date -u '+%F %T') start $name" >> $out/../start_stop.log
taskset -c ${CORES:-8-11} nice -n 10 $HOME/Source/venv-s13/bin/python -I solver/harmony/implosion/euler_nonradial_checks.py count "$@" > $out/$name.json 2> $out/$name.err
echo $? > $out/$name.exit
echo "$(date -u '+%F %T') end $name exit $(cat $out/$name.exit)" >> $out/../start_stop.log
