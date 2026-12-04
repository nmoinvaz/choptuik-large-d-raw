#!/bin/bash
# the command of lemmas_M_runs/mutations_jump.log: the three jump entries of mutations_M.py, console output redirected
cd /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f6/work/solver/proof || exit 1
date -u '+start %Y-%m-%d %H:%M:%S' > /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f6/run_jump.time
nice -n 10 ~/Source/choptuik-large-d/.venv/bin/python mutations_M.py --only=jump_partial_M3,jump_swap_M3,jump_coords_M3 > lemmas_M_runs/mutations_jump.log 2>&1
echo "exit $?" >> /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f6/run_jump.time
date -u '+end %Y-%m-%d %H:%M:%S' >> /tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/f6/run_jump.time
