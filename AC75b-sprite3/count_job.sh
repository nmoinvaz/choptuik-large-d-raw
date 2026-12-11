#!/usr/bin/env bash
# usage: count_job.sh NAME ARGS...   (run from ~/wac75b with ~/venv active); writes counts/NAME.json, .err, .exit
cd ~/wac75b && source ~/venv/bin/activate
name=$1; shift
nice -n 10 python3 -I solver/harmony/implosion/euler_nonradial_checks.py count "$@" > ~/outac75b/counts/$name.json 2> ~/outac75b/counts/$name.err
echo $? > ~/outac75b/counts/$name.exit
