#!/bin/bash
# #1153 (t5's order, 2026-12-09): D 3.021 to |F| < 1e-12 in at most 4 calls and by 2026-12-10 10:00 UTC; 3.020 is not started here.
# Stops unit i1153m384 (the whole cgroup) when the 3.021 done file appears, when 4 calls ended with |F| >= 1e-12, or at the deadline.
O=$HOME/Source/choptuik-large-d-raw/I1153-dh170/m384
PY=$HOME/Source/choptuik-1153-m384/.venv/bin/python3
DL=$(date -u -d '2026-12-10 10:00' +%s)
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC watch: $*" >> $O/run.log; }
say "start, deadline 2026-12-10 10:00 UTC"
while systemctl --user is-active --quiet i1153m384; do
  if [ -f $O/m384_done_D3.021.txt ]; then say "3.021 done: $(cat $O/m384_done_D3.021.txt); stop before 3.020"; systemctl --user stop i1153m384; exit 0; fi
  if [ "$(date -u +%s)" -ge $DL ]; then say "deadline: stop"; systemctl --user stop i1153m384; exit 0; fi
  r=$($PY -I -c "
import json
rows=[json.loads(l) for l in open('$O/m384_D3.0210_M384.jsonl') if l.strip()]
print(len(rows)-1, rows[-1]['F'])
" 2>/dev/null)
  set -- $r
  if [ -n "${1:-}" ] && [ "$1" -ge 4 ] && $PY -I -c "import sys; sys.exit(0 if float('$2') >= 1e-12 else 1)"; then
    say "4 calls ended with |F| $2 >= 1e-12: stop"; systemctl --user stop i1153m384; exit 0; fi
  sleep 30
done
say "unit ended"
