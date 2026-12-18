#!/bin/bash
# run the certify_M2_fd.py points of a job file (lines: M k s delta out [chart|centre=f]) in 2 processes, 900 s cap each
# usage: fd_jobs.sh SRC JOBFILE LOG   (SRC: a copy of solver/proof, so that edits cannot reach running points)
set -u
SRC=$1; JOBS=$2; LOG=$3; PY=${PY:-python3}
cd "$SRC" || exit 2
export PY LOG
one() {
  set -- $1
  local M=$1 k=$2 s=$3 d=$4 out=$5 src=${6:-centre=data/M7_zero_mp_check.json}
  [ -s "$out" ] && return 0
  case $src in centre=*) arg="--centre=${src#centre=}";; *) arg="--chart=$src";; esac
  nice -n 10 gtimeout 900 $PY certify_M2_fd.py run $M $arg --k=$k --s=$s --delta=$d --out=$out >> "$LOG" 2>&1
  echo "exit $? M=$M k=$k s=$s delta=$d $(date -u '+%H:%M:%S')" >> "$LOG"
}
export -f one
grep -v '^#' "$JOBS" | tr '\n' '\0' | xargs -0 -P 2 -I{} bash -c 'one "$1"' _ {}
echo "fd jobs done $(date -u '+%H:%M:%S')" >> "$LOG"
