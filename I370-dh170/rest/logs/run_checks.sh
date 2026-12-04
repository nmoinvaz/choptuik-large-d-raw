#!/bin/bash
# check_numbers.py --selftest and check_links.py on the branch worktree (after the gslow commits; the log commit touches neither)
O=$HOME/Source/raw-i1162/I370-dh170/rest/logs
cd $HOME/Source/choptuik-370rest || exit 1
git rev-parse HEAD > $O/checks_commit
date -u '+%Y-%m-%d %H:%M:%S' > $O/check_numbers.start
OPENBLAS_NUM_THREADS=1 nice -n 10 $HOME/Source/choptuik-large-d/.venv/bin/python check_numbers.py --selftest > $O/check_numbers_selftest.log 2>&1; echo $? > $O/check_numbers_selftest.rc
date -u '+%Y-%m-%d %H:%M:%S' > $O/check_numbers.end
nice -n 10 $HOME/Source/choptuik-large-d/.venv/bin/python check_links.py > $O/check_links.log 2>&1; echo $? > $O/check_links.rc
date -u '+%Y-%m-%d %H:%M:%S' > $O/check_links.end
