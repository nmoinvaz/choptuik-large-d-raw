#!/bin/bash
# stamps.sh: the run's progress lines with the clock, until the chain unit ends (one last pass after)
F=~/Source/raw-1274/I1274-dh610/d300953125_m320_h22
L=$F/run.log; seen=0
pass() { [ -f $L ] || return 0; t=$(wc -l < $L); if [ "$t" -gt "$seen" ]; then tail -n +$((seen+1)) $L | grep -E '^\[ *[0-9]+ s\]' | while read -r ln; do echo "$(date -u '+%F %T') $ln" >> $F/stamps.log; done; seen=$t; fi; }
while systemctl --user is-active -q chain-h22-1274-d300953125-dh610; do pass; sleep 20; done
pass
