#!/bin/bash
# #1129: R2 (b) again after the fix of resume_state (rows of U, V are views; v1_* is the failed first run).
{
cd "$(dirname "$0")"
PY=/Users/nathan/venv-314/bin/python
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
U=$S/dh370pkg
log() { echo "== $1 $2 $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_r.txt; }
log jobR2b start
log r2_resume start
timeout 3600 nice -n 15 $PY ./ser_clock.py resume $U/D2000.npz mobt_r 60 2601 r2_resume --from=r2_stop --hmob=2 \
  --every=10 > r2_resume.log 2>&1; log r2_resume "rc $? end"
nice -n 15 $PY rs_cmp.py r2_straight r2_resume --expect=pass --k0=40 --planted=.. --json=cmp_r2_resume.json \
  > cmp_r2_resume.log 2>&1; log cmp_r2_resume "rc $?"
log jobR2b done
exit
}
