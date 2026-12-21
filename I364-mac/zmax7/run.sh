#!/bin/bash
# run.sh NAME SCRIPT ARGS...: runs SCRIPT ARGS (a script in $S) under nice 10, writes NAME.out (command first) and a
# runs.tsv row (name, start, end, seconds, exit status, command). $P the Python, $S the scripts' folder, $OUT this folder.
P=/Users/nathan/venv-314/bin/python
S=/Users/nathan/Source/choptuik-large-d/.claude/worktrees/agent-a390e125f74012e4e/solver/proof
OUT=$(cd "$(dirname "$0")" && pwd)
name=$1; shift
script=$1; shift
args=("$@")
shown="${args[*]//$OUT/\$OUT}"
start=$(date -u '+%Y-%m-%d %H:%M:%S'); t0=$(date +%s)
{
  echo "\$ \$P \$S/$script $shown   (start $start UTC, commit $(git -C "$S" rev-parse --short HEAD))"
  cd "$S" && nice -n 10 "$P" "$script" "${args[@]}"
} > "$OUT/$name.out" 2>&1
rc=$?
end=$(date -u '+%Y-%m-%d %H:%M:%S')
echo "exit $rc" >> "$OUT/$name.out"
printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$name" "$start" "$end" "$(( $(date +%s) - t0 ))" "$rc" "$script $shown" >> "$OUT/runs.tsv"
exit $rc
