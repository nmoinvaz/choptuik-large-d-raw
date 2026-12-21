#!/bin/bash
# after chain1: the parts of L at M = 7 and their comparison with M = 5 (run from this folder)
cd "$(dirname "$0")"
OUT=$(pwd)
S=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a390e125f74012e4e/solver/proof
P=/Users/nathan/venv-314/bin/python
{ echo "\$ cd \$S && \$P \$OUT/loops.py 7 \$OUT/loops_M7.json   (start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, commit $(git -C "$S" rev-parse --short HEAD))"
  cd "$S" && nice -n 10 "$P" "$OUT/loops.py" 7 "$OUT/loops_M7.json"; echo "exit $?"; } > "$OUT/loops_M7.out" 2>&1
cd "$OUT"
{ echo "\$ \$P loops.py compare ../zmax5/loops_M5.json loops_M7.json   ($(date -u '+%Y-%m-%d %H:%M:%S') UTC)"
  nice -n 10 "$P" loops.py compare ../zmax5/loops_M5.json loops_M7.json; echo "exit $?"; } > loops_compare57.out 2>&1
echo "chain2 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain2.log
