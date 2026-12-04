#!/bin/bash
# Issue #424: one RT solve with #163's options, from a state resampled exactly to a grid, at the state's D.
#   run_one.sh OUTDIR TAG START GRID KC [extra rt_run.py options...]
# KC is --centre (0: the collocation of #145, #163 and #164). Newton's target 1e-40 (D 50.007491).
HERE="$HOME/out424"
CODE="$HOME/w424"
export MULTIDOUBLE_SITE="$HOME/out424/mdsite"
cd "$CODE" || exit 2
OUT=$1; TAG=$2; ST=$3; G=$4; KC=$5
shift 5
OPTS="--solver mp --tol 1e-12 --max_products 250 --refresh_dz 1e-5 --patient --it_max 20 --full_below 1e-4 --newton_tol 1e-40 --resample_mp"
mkdir -p "$HERE/$OUT"
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') UTC $TAG $G centre $KC from $ST $* (code: main $(git rev-parse --short HEAD) + uncommitted changes)"
s=$(date +%s)
nice -n 10 "$HOME/venv/bin/python" solver/rt/rt_run.py --start "$ST" --grids "$G" $OPTS --centre "$KC" \
    --out "$HERE/$OUT" --tag "$TAG" "$@"
rc=$?
echo "== $(date -u '+%Y-%m-%d %H:%M:%S') UTC exit $rc $TAG, wall $(( $(date +%s) - s )) s"
exit $rc
