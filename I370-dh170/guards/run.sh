#!/bin/bash
# the two guard scripts of #1158 on the port (cwd solver/proof of the port's worktree), then on the base worktree
for T in choptuik-370 choptuik-370base; do
  cd $HOME/Source/$T/solver/proof || exit 1
  for S in centre_guards fixed_point_guards; do
    date -u '+%Y-%m-%d %H:%M' > /home/nathan/Source/raw-i1162/I370-dh170/guards/${S}_$T.start
    PY=/home/nathan/Source/choptuik-large-d/.venv/bin/python RAW=$HOME/Source/raw-i1162 OPENBLAS_NUM_THREADS=1 nice -n 10 bash $S.sh > /home/nathan/Source/raw-i1162/I370-dh170/guards/${S}_$T.log 2>&1
    echo $? > /home/nathan/Source/raw-i1162/I370-dh170/guards/${S}_$T.rc
    date -u '+%Y-%m-%d %H:%M' > /home/nathan/Source/raw-i1162/I370-dh170/guards/${S}_$T.end
  done
done
