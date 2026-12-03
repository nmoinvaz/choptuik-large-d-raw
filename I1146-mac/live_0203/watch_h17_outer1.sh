#!/bin/bash
# reads mm5's live rls.log (read-only) every 900 s for h17 outer 1's target line; stops after 40 polls (10 h) or when pid 23285 is gone
{
R=/Users/nathan/Source/choptuik-large-d-raw/I1098-mm5/ladder/D50000/tail
for i in $(seq 1 40); do
  L=$(hc exec --on macmini-m5-pro grep -E "^  h17 outer 1: target |^  h17: " $R/rls.log 2>/dev/null)
  if [ -n "$L" ]; then echo "DONE $(date -u '+%H:%M UTC')"; echo "$L"; exit 0; fi
  P=$(hc exec --on macmini-m5-pro "ps -p 23285 -o pid=" 2>/dev/null | tr -d ' \n')
  if [ "$P" != "23285" ]; then echo "PROCESS GONE $(date -u '+%H:%M UTC') (ps said: '$P')"; exit 2; fi
  sleep 900
done
echo "TIMEOUT $(date -u '+%H:%M UTC')"; exit 1
}
