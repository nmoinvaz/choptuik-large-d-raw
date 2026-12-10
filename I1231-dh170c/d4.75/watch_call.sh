#!/bin/bash
# Stops unit $1 when no new "Newton call" line has appeared in out/lift_D4.75.log for $2 seconds (a call over the limit).
U=$1; LIM=$2; L=out/lift_D4.75.log; n=-1; t=$(date +%s)
while [ "$(systemctl --user is-active $U)" = active ]; do
  c=$(grep -c "Newton call" $L 2>/dev/null); [ "$c" != "$n" ] && { n=$c; t=$(date +%s); }
  [ $(( $(date +%s) - t )) -gt "$LIM" ] && { echo "CALL OVER $LIM s: stopping $U $(date -u +%T)"; systemctl --user stop $U; break; }
  sleep 10
done
echo "unit $U ended $(date -u +%T)"
