#!/bin/bash
# #1153 cont384: lifts the step's 8 h timeout to 10 h. timeout (pid $1) is stopped, so its expiry stays pending; it is continued
# when the pilot (pid $2) ends, or at the 10 h mark ($3, epoch seconds), when the pending expiry then ends the pilot.
set -u
TP=$1; PP=$2; END=$3
kill -STOP $TP || exit 1
echo "$(date -u '+%F %T') UTC cap: timeout $TP stopped, release at pilot $PP end or $(date -u -d @$END '+%F %T') UTC" >> $HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384/run.out
while kill -0 $PP 2>/dev/null && [ $(date +%s) -lt $END ]; do sleep 20; done
kill -CONT $TP
echo "$(date -u '+%F %T') UTC cap: timeout $TP continued (pilot alive: $(kill -0 $PP 2>/dev/null && echo yes || echo no))" >> $HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/cont384/run.out
