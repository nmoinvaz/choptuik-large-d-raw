#!/bin/bash
# #1153 (t5's order, 2026-12-09): stop unit i1153m384 once call 1 of D 3.021 has written its checkpoint.
# The pilot logs "Newton call 2" only after save(_ckpt.npz), so the state is complete when the line appears.
O=$HOME/Source/choptuik-large-d-raw/I1153-dh170/m384
L=$O/m384_D3.0210_M384.log
say() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC watch2: $*" >> $O/run.log; }
say "start"
while systemctl --user is-active --quiet i1153m384; do
  if grep -q "Newton call 2 of" $L; then
    say "call 2 began: stop the unit (call 1 state: $(ls $O/m384_D3.0210_M384_ckpt.npz 2>&1))"
    systemctl --user stop i1153m384; exit 0
  fi
  sleep 5
done
say "unit ended"
