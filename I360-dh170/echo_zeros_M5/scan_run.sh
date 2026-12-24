#!/bin/bash
# scan_run.sh J...: scan_r.py for each row in turn
source /home/nathan/Source/out-360s5/env.sh
for j in "$@"; do $PY /home/nathan/Source/out-360s5/scan_r.py $j; done
