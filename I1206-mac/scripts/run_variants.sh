#!/bin/bash
# #1206 pre-registered variants of the real scan (criteria.md); one process at a time under nice
cd "$(dirname "$0")" || exit 1
PY=$HOME/Source/choptuik-1169-bump-venv/bin/python
export PYTHONDONTWRITEBYTECODE=1
run() { tag=$1; shift; nice -n 10 $PY -I scan_real.py --tag "$tag" "$@" > "../real_$tag.out" 2>&1; }
run floor1e-23 --floor 1e-23
run floor1e-21 --floor 1e-21
run tscale_third --tilted-scale 0.333333
run tscale_x3 --tilted-scale 3
run incl_excluded --include-excluded 1
echo variants done
