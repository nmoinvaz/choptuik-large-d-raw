#!/bin/bash
# run3.sh NAME: one spec line of runs3 under the audit, the files the builder reads
cd /home/nathan/Source/i1191-dh370-work/runs3
line=$(grep "^$1|" specs.txt) || exit 2
IFS='|' read -r n cwd to script args <<< "$line"
cd /home/nathan/Source/choptuik-1191/$cwd
s=$(date +%s)
timeout $to nice -n 10 /home/nathan/Source/venv-1169/bin/python /home/nathan/Source/choptuik-1191/solver/proof/float64_audit.py --json=/home/nathan/Source/i1191-dh370-work/runs3/$n.json /home/nathan/Source/choptuik-1191/$script $args > /home/nathan/Source/i1191-dh370-work/runs3/$n.out 2> /home/nathan/Source/i1191-dh370-work/runs3/$n.err
echo $? > /home/nathan/Source/i1191-dh370-work/runs3/$n.exit
echo $(($(date +%s)-s)) > /home/nathan/Source/i1191-dh370-work/runs3/$n.time
