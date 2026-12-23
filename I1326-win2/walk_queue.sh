#!/bin/bash
# the walk down from D 1291: the known solution first, the second one only when every known point meets its bar
cd "$(dirname "$0")"; export HP=C:/Users/nathan/Source/choptuik-second/hp PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
export PYG=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
bash walk.sh known 5 8 896r 747r 519 360 300 250
grep -q '^end: all points solved' walk_known/run.log || exit 2
bash walk.sh second 5 8 896r 747r 519 360 300 250
