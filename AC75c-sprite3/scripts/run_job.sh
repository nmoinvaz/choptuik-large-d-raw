#!/usr/bin/env bash
# usage: run_job.sh NAME COMMAND...   runs COMMAND from ~/wac75c with the venv, nice; stdout to ~/outac75c/logs/NAME.log, exit code to NAME.exit
source ~/venv/bin/activate; cd ~/wac75c
name=$1; shift
nice -n 10 "$@" > ~/outac75c/logs/$name.log 2>&1
echo $? > ~/outac75c/logs/$name.exit
