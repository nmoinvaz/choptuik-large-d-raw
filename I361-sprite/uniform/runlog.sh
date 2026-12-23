#!/bin/zsh
# usage: runlog.sh NAME args...   (runs route3_super.py from solver/proof, logs to ~/out361n/logs/NAME.log, appends the exit code to cmds.txt)
name=$1; shift
cd ~/w361n/solver/proof
( ulimit -v 4500000; nice -n 10 ~/venv/bin/python route3_super.py "$@" > ~/out361n/logs/$name.log 2>&1 )
ec=$?
echo "$name | route3_super.py $* | exit $ec | $(date -u '+%F %H:%M')" >> ~/out361n/cmds.txt
