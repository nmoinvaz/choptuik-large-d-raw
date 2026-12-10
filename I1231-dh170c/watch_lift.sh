#!/bin/bash
# Stops unit $1 when a highm_check.py lift has run over $2 seconds, or the unit's memory passed 24 GB; prints one line per event.
U=$1; LIM=$2
while [ "$(systemctl --user is-active $U)" = active ]; do
  P=$(pgrep -f "highm_check.py lift" | head -1)
  if [ -n "$P" ]; then
    E=$(ps -o etimes= -p "$P" | tr -d ' ')
    [ -n "$E" ] && [ "$E" -gt "$LIM" ] && { echo "LIFT OVER $LIM s ($E s): stopping $U $(date -u +%T)"; systemctl --user stop $U; break; }
  fi
  M=$(systemctl --user show $U -p MemoryCurrent --value 2>/dev/null)
  [ -n "$M" ] && [ "$M" != "[not set]" ] && [ "$M" -gt 25769803776 ] 2>/dev/null && { echo "MEMORY OVER 24 GB ($M): stopping $U"; systemctl --user stop $U; break; }
  sleep 10
done
echo "unit $U ended $(date -u +%T): $(cat step.exit 2>/dev/null | tail -1)"
