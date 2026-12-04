#!/bin/bash
# fixed_point_guards.sh on the worktree twice (the second run checks reproducibility); cwd solver/proof
O=$HOME/Source/raw-i1162/I370-dh170/rest/guards_regen
cd $HOME/Source/choptuik-370rest/solver/proof || exit 1
git rev-parse HEAD > $O/commit
git -C $HOME/Source/raw-i1162 rev-parse HEAD > $O/raw_commit
for k in 1 2; do
  date -u '+%Y-%m-%d %H:%M:%S' > $O/run$k.start
  PY=$HOME/Source/choptuik-large-d/.venv/bin/python RAW=$HOME/Source/raw-i1162 OPENBLAS_NUM_THREADS=1 nice -n 10 bash fixed_point_guards.sh > $O/run$k.log 2>&1
  echo $? > $O/run$k.rc
  date -u '+%Y-%m-%d %H:%M:%S' > $O/run$k.end
done
