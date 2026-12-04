#!/bin/bash
cd $HOME/Source/choptuik-370 || exit 1
date -u '+%Y-%m-%d %H:%M' > /home/nathan/Source/raw-i1162/I370-dh170/logs/check_numbers_rebased.start
OPENBLAS_NUM_THREADS=1 nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python check_numbers.py --selftest > /home/nathan/Source/raw-i1162/I370-dh170/logs/check_numbers_selftest_rebased.log 2>&1; echo $? > /home/nathan/Source/raw-i1162/I370-dh170/logs/check_numbers_selftest_rebased.rc
date -u '+%Y-%m-%d %H:%M' > /home/nathan/Source/raw-i1162/I370-dh170/logs/check_numbers_rebased.end
nice -n 10 /home/nathan/Source/choptuik-large-d/.venv/bin/python check_links.py > /home/nathan/Source/raw-i1162/I370-dh170/logs/check_links_rebased.log 2>&1; echo $? > /home/nathan/Source/raw-i1162/I370-dh170/logs/check_links_rebased.rc
