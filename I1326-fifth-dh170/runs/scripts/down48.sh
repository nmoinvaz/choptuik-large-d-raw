#!/bin/bash
echo "down48 start $(date -u '+%F %T')"
/home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Source/out-1326s5/scripts/down48.py /home/nathan/Source/out-1326s5/s48 "$1" 2 5
echo "down48 exit $? $(date -u '+%F %T')"
