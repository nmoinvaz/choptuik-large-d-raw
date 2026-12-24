#!/bin/bash
source /home/nathan/Source/out-360s5/env.sh
for j in "$@"; do $PY /home/nathan/Source/out-360s5/scan_first3.py $j; done
