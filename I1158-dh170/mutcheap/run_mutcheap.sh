#!/bin/bash
# regenerate lemmas_M_runs/mutations_cheap.log by its own command (the 13 cheap entries); usage: bash run_mutcheap.sh
W=/home/nathan/Source/choptuik-1158mc
P=/home/nathan/Source/choptuik-large-d/.venv/bin/python
H=$(cd "$(dirname "$0")" && pwd)
cd $W/solver/proof || exit 9
{ date -u '+%F %T'; git rev-parse HEAD; $P --version; $P -c "import flint; print('python-flint', flint.__version__)"; } > $H/run_start.txt
nice -n 10 $P mutations_M.py > lemmas_M_runs/mutations_cheap.log 2> $H/run_stderr.txt
echo $? > $H/run_rc.txt
date -u '+%F %T' > $H/run_end.txt
cp lemmas_M_runs/mutations_cheap.log $H/mutations_cheap_new.log
