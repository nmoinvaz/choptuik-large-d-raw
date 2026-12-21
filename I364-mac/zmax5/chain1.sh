#!/bin/bash
# the M = 5 controls, the loop analysis and the 12 x 25 grid, one after another (run from this folder)
cd "$(dirname "$0")"
OUT=$(pwd)
S=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a5f7e4aeb42d50c2e/solver/proof
P=/Users/nathan/venv-314/bin/python
bash run.sh ctl_M5_jac zmax --M=5 --kappas=0.3 --mutate=jac
bash run.sh ctl_M5_drop zmax --M=5 --kappas=0.3 --mutate=drop
bash run.sh ctl_M5_trunc zmax --M=5 --kappas=0.3 --mutate=trunc
{ echo "\$ cd \$S && \$P \$OUT/loops.py 5 \$OUT/loops_M5.json   (start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, commit $(git -C "$S" rev-parse --short HEAD))"
  cd "$S" && nice -n 10 "$P" "$OUT/loops.py" 5 "$OUT/loops_M5.json"; echo "exit $?"; } > "$OUT/loops_M5.out" 2>&1
cd "$OUT"
bash run.sh zmax_M5_fine zmax --M=5 --kappas=0.2,0.25,0.3,0.35,0.4,0.5,0.6 --nr=12 --na=25 --json=$OUT/zmax_M5_fine.json
echo "chain1 done $(date -u '+%Y-%m-%d %H:%M:%S')" >> chain1.log
