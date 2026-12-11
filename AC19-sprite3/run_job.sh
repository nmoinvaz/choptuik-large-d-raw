#!/bin/bash
# run_job.sh TAG CMD...  : runs CMD (cwd = magnetism dir, venv active), log to ~/outac19/TAG.log, exit code to ~/outac19/TAG.exit
tag=$1; shift
cd /home/sprite/wac19/solver/harmony/magnetism
source /home/sprite/venv/bin/activate
nice -n 10 "$@" > /home/sprite/outac19/$tag.log 2>&1
echo $? > /home/sprite/outac19/$tag.exit
