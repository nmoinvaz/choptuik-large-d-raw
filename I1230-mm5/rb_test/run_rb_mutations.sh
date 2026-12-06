#!/bin/bash
# (environment PL = planted dir, CACHE = F rows file; the defaults are the old kernel's)
# the main run again from the cached F rows (writes rb_test.json), then each mutation: each must exit 1 on the check it names;
# then the random-V control at six more seeds. Arguments: SITE TAG (the outputs are rb_<TAG>_*.log).
SITE=$1; TAG=$2; shift 2
cd "$(dirname "$0")"
P=$HOME/venv-i1157/bin/python
PL=${PL:-/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/96af23f0-8bc6-4d46-89e9-788d95b17db4/scratchpad/i1129raw/planted}
CACHE=${CACHE:-rb_F.json}
run() { name=$1; shift; nice -n 10 $P -I rb_test.py --planted=$PL --nmax=24 --ritz_k=28 --cache=$CACHE --reuse=1 --site=$SITE "$@" > rb_${TAG}_$name.log 2>&1; echo "$name rc $?: $(tail -n 1 rb_${TAG}_$name.log | cut -c1-160)"; }
run main --out=rb_test_$TAG.json "$@"
for m in kernel rb bar wrongU ctlV; do run mut_$m --mutate=$m "$@"; done
for s in 1 2 3 4 5 6; do run ctl_seed$s --ctl_seed=$s "$@"; done
