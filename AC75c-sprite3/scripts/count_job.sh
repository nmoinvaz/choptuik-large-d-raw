#!/usr/bin/env bash
# usage: count_job.sh NAME ARGS...   (ARGS go to `euler_nonradial_checks.py count`); writes ~/outac75c/counts/NAME.json, .err, .exit
source ~/venv/bin/activate; cd ~/wac75c
name=$1; shift
start=$(date +%s)
nice -n 10 python3 -I solver/harmony/implosion/euler_nonradial_checks.py count "$@" > ~/outac75c/counts/$name.json 2> ~/outac75c/counts/$name.err
echo $? > ~/outac75c/counts/$name.exit
