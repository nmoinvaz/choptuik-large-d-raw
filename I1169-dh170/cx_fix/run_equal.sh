#!/bin/bash
# run_equal.sh TAG HPDIR [--ulp]: cx_equal.py at the D 8.25 M32 state on one hp checkout's module
cd "$(dirname "$0")"
tag=$1; hp=$2; shift 2
st=/home/nathan/Source/choptuik-large-d/hp/data/modecount_state_D8.2500_M32.npz
[ -e "equal_$tag.json" ] && { echo "equal_$tag.json exists" >&2; exit 2; }
nice -n 10 ~/Source/choptuik-1157/.venv/bin/python -I cx_equal.py "$hp" "$st" "equal_$tag.json" "$@" > "equal_$tag.log" 2>&1
echo "$tag exit $? at $(date -u '+%Y-%m-%dT%H:%M:%SZ')" >> exits.txt
