#!/bin/bash
# winding count on the x2 M = 5 grid; extra args go to third_zero.py cells
O=$HOME/Source/out-1326x3/x2m5
cd $HOME/Source/choptuik-1326x3/solver/inner_stokes || exit 2
exec $HOME/Source/venv-360n/bin/python third_zero.py cells --grid=$O/seed_grid.jsonl --grid=$O/grid.jsonl \
  --A=3.376473057,0.075,5 --w=0.161497981,0.025,5 --max_move=0.03 "$@"
