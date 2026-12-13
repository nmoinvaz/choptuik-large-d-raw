#!/bin/bash
# stamps.sh LOG UNIT: date -u beside each new log line
last=0
while systemctl --user is-active $2 >/dev/null; do
  n=$(wc -l < $1); if [ $n -gt $last ]; then sed -n "$((last+1)),${n}p" $1 | while IFS= read -r l; do echo "$(date -u '+%F %T') ${l:0:200}"; done; last=$n; fi; sleep 20; done
echo "$(date -u '+%F %T') unit ended"
